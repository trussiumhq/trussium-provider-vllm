"""Offline contract tests for the vLLM provider plugin."""

import asyncio
import json
from typing import Any

import httpx
from trussium.capabilities.chat import (
    ChatCompletionRequest,
    ChatMessage,
    ChatRole,
    ChatStreamEndEvent,
    ChatStreamErrorEvent,
    ChatStreamEvent,
)

from trussium_provider_vllm import VLLMChatCapability


def request(stream: bool = False) -> ChatCompletionRequest:
    return ChatCompletionRequest(
        model="qwen",
        messages=[ChatMessage(role=ChatRole.USER, content="hello")],
        stream=stream,
    )


def test_complete_normalizes_vllm_response() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/chat/completions"
        return httpx.Response(
            200,
            json={
                "id": "chat-1",
                "model": "qwen",
                "choices": [
                    {
                        "index": 0,
                        "message": {"role": "assistant", "content": "hi"},
                        "finish_reason": "stop",
                    }
                ],
                "usage": {
                    "prompt_tokens": 2,
                    "completion_tokens": 1,
                    "total_tokens": 3,
                },
            },
        )

    capability = VLLMChatCapability(
        "http://vllm",
        client=httpx.AsyncClient(transport=httpx.MockTransport(handler), base_url="http://vllm"),
    )
    response = asyncio.run(capability.complete(request()))
    assert response.provider == "vllm"
    assert response.choices[0].message.content == "hi"


def test_stream_normalizes_sse_lifecycle() -> None:
    captured: dict[str, Any] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["body"] = json.loads(request.content.decode("utf-8"))
        body = 'data: {"id":"chat-1","model":"qwen","choices":[{"delta":{"content":"hi"},"finish_reason":null}]}\ndata: {"id":"chat-1","model":"qwen","choices":[{"delta":{},"finish_reason":"stop"}],"usage":{"prompt_tokens":2,"completion_tokens":1,"total_tokens":3}}\ndata: [DONE]'
        return httpx.Response(200, text=body, headers={"content-type": "text/event-stream"})

    client = httpx.AsyncClient(transport=httpx.MockTransport(handler), base_url="http://vllm")
    capability = VLLMChatCapability("http://vllm", client=client)

    async def collect() -> list[ChatStreamEvent]:
        return [event async for event in capability.stream(request(True))]

    events = asyncio.run(collect())
    assert [event.type for event in events] == ["start", "delta", "end"]
    assert captured["body"]["stream_options"] == {"include_usage": True}
    assert isinstance(events[-1], ChatStreamEndEvent)
    assert events[-1].usage.total_tokens == 3


def test_non_streaming_payload_omits_stream_options() -> None:
    payload = VLLMChatCapability._payload(request(), stream=False)
    assert "stream_options" not in payload


def test_http_errors_are_bounded() -> None:
    client = httpx.AsyncClient(
        transport=httpx.MockTransport(lambda request: httpx.Response(429)),
        base_url="http://vllm",
    )
    capability = VLLMChatCapability("http://vllm", client=client)

    async def collect() -> list[ChatStreamEvent]:
        return [event async for event in capability.stream(request(True))]

    events = asyncio.run(collect())
    assert isinstance(events[0], ChatStreamErrorEvent)
    assert events[0].code == "vllm_rate_limited"


def test_complete_translates_multimodal_content_parts() -> None:
    captured: dict[str, Any] = {}

    def handler(req: httpx.Request) -> httpx.Response:
        captured["body"] = json.loads(req.content.decode("utf-8"))
        return httpx.Response(
            200,
            json={
                "id": "chatcmpl-mm",
                "model": "qwen-vl",
                "choices": [
                    {
                        "index": 0,
                        "message": {"role": "assistant", "content": "It shows an editor."},
                        "finish_reason": "stop",
                    }
                ],
                "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
            },
        )

    client = httpx.AsyncClient(
        transport=httpx.MockTransport(handler),
        base_url="http://vllm",
    )
    capability = VLLMChatCapability("http://vllm", client=client)
    mm_request = ChatCompletionRequest.model_validate(
        {
            "model": "qwen-vl",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "What is on this screen?"},
                        {
                            "type": "image",
                            "data": "aGVsbG8=",
                            "media_type": "image/png",
                            "detail": "high",
                        },
                        {
                            "type": "image",
                            "url": "https://example.com/screen.png",
                            "detail": "low",
                        },
                    ],
                }
            ],
        }
    )

    response = asyncio.run(capability.complete(mm_request))

    assert response.choices[0].message.content == "It shows an editor."
    assert captured["body"]["messages"] == [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What is on this screen?"},
                {
                    "type": "image_url",
                    "image_url": {"url": "data:image/png;base64,aGVsbG8=", "detail": "high"},
                },
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/screen.png", "detail": "low"},
                },
            ],
        }
    ]
