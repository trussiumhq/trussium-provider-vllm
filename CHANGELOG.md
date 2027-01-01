# CHANGELOG

<!-- version list -->

## v0.2.2 (2027-01-01)

### Bug Fixes

- **ci**: Keep vLLM release lockfile in sync
  ([#36](https://github.com/trussiumhq/trussium-provider-vllm/pull/36),
  [`89fa3d5`](https://github.com/trussiumhq/trussium-provider-vllm/commit/89fa3d57241d73651bc0d40e9dd9d8fb4fc9537e))


## v0.2.1 (2026-12-16)

### Bug Fixes

- Request usage in streaming completions
  ([#35](https://github.com/trussiumhq/trussium-provider-vllm/pull/35),
  [`062e718`](https://github.com/trussiumhq/trussium-provider-vllm/commit/062e7181c9a1827b9a4e1bb445be755baf891fba))

- Request usage on vLLM streams
  ([#35](https://github.com/trussiumhq/trussium-provider-vllm/pull/35),
  [`062e718`](https://github.com/trussiumhq/trussium-provider-vllm/commit/062e7181c9a1827b9a4e1bb445be755baf891fba))

### Chores

- **deps**: Refresh uv.lock for dependency audit
  ([#31](https://github.com/trussiumhq/trussium-provider-vllm/pull/31),
  [`9d07c5d`](https://github.com/trussiumhq/trussium-provider-vllm/commit/9d07c5db072a8a1075c1086b9e0c8b637aa6e4f3))

### Code Style

- **ci**: Format chat.py with ruff
  ([#33](https://github.com/trussiumhq/trussium-provider-vllm/pull/33),
  [`574901d`](https://github.com/trussiumhq/trussium-provider-vllm/commit/574901d9a01b024a1a6218586dbf951f7968cab3))

### Testing

- Narrow stream end usage assertion
  ([#35](https://github.com/trussiumhq/trussium-provider-vllm/pull/35),
  [`062e718`](https://github.com/trussiumhq/trussium-provider-vllm/commit/062e7181c9a1827b9a4e1bb445be755baf891fba))


## v0.2.0 (2026-12-02)

### Features

- **chat**: Support multimodal vision content parts
  ([#29](https://github.com/trussiumhq/trussium-provider-vllm/pull/29),
  [`da86ece`](https://github.com/trussiumhq/trussium-provider-vllm/commit/da86ecec9ce09ba9477b747403c6427e90296a27))


## v0.1.2 (2026-12-02)

### Bug Fixes

- **deps**: Update trussium pin to v1.30.2
  ([#27](https://github.com/trussiumhq/trussium-provider-vllm/pull/27),
  [`38ccb84`](https://github.com/trussiumhq/trussium-provider-vllm/commit/38ccb84e819f6ce8d7ff9c21ef9b8ad679af5b28))

### Chores

- **deps**: Bump opentelemetry-api from 1.45.1 to 1.45.2
  ([#25](https://github.com/trussiumhq/trussium-provider-vllm/pull/25),
  [`5b50864`](https://github.com/trussiumhq/trussium-provider-vllm/commit/5b50864f19690dd49f023eea4a8adfc377c64650))


## v0.1.1 (2026-10-25)

### Bug Fixes

- **security**: Audit provider dependencies and update GitPython
  ([#24](https://github.com/trussiumhq/trussium-provider-vllm/pull/24),
  [`b025168`](https://github.com/trussiumhq/trussium-provider-vllm/commit/b025168129382f49c34c77aaa4ba74385bfddb04))

### Chores

- **deps**: Bump actions/checkout from 4 to 7
  ([#20](https://github.com/trussiumhq/trussium-provider-vllm/pull/20),
  [`4ff992a`](https://github.com/trussiumhq/trussium-provider-vllm/commit/4ff992aa0df44cf07b713fa7a514a203551e67f5))

- **deps**: Bump actions/setup-python from 5 to 7
  ([#19](https://github.com/trussiumhq/trussium-provider-vllm/pull/19),
  [`d752207`](https://github.com/trussiumhq/trussium-provider-vllm/commit/d752207bc8ea1ebf5fa6decf4b751da9c00ab12f))

- **deps**: Bump astral-sh/setup-uv from 5 to 7
  ([#17](https://github.com/trussiumhq/trussium-provider-vllm/pull/17),
  [`a8ee470`](https://github.com/trussiumhq/trussium-provider-vllm/commit/a8ee47095a5be8c0bc8ae1c13f0fd773b5e1de54))

- **deps**: Configure Dependabot updates
  ([#16](https://github.com/trussiumhq/trussium-provider-vllm/pull/16),
  [`bc471e0`](https://github.com/trussiumhq/trussium-provider-vllm/commit/bc471e019ce66478577aab64df82d8c5dc4625ae))

- **deps-dev**: Update gitpython requirement from <3.1.44 to <3.1.63
  ([#18](https://github.com/trussiumhq/trussium-provider-vllm/pull/18),
  [`fcbd9a1`](https://github.com/trussiumhq/trussium-provider-vllm/commit/fcbd9a1fbbbc65649395867ec45122585ea3f101))

- **deps-dev**: Update gitpython requirement from <3.1.63 to <3.2.1
  ([#21](https://github.com/trussiumhq/trussium-provider-vllm/pull/21),
  [`586a439`](https://github.com/trussiumhq/trussium-provider-vllm/commit/586a439e80a9fb139422283d32d1aa95afa0cce0))


## v0.1.0 (2026-08-26)

- Initial Release
