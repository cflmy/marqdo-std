# marqdo-std-encoding

本仓负责 Base64、Base32 与 Hex 严格无损编解码（`std:encoding`）。当前状态为 `active`。

## 模块与入口

- `modules/encoding.mq.md`：对外发布的唯一模块源码（冻结发布路径 `encoding.mq.md`）。
- `tests/`：独立验收用的 `.mq.md` 源与 `tests/cases/*.json` 断言。
- `scripts/test.sh`：独立 CI/验收入口，需显式传入 `MARQDO_BIN` 与包含 `encoding.mq.md` 的 `MARQDO_STDLIB_DIR`。

## 依赖与平台

- 依赖已验证的 `marqdo` CLI 与默认 Stdlib Bundle 中的 `std:text/utf8`（纯计算，支持 `--mode pure`，跨平台）。

[仓库规范](https://github.com/cflmy/marqdo/blob/main/docs/REPOSITORY-CONVENTIONS.md) · [开发流程](https://github.com/cflmy/marqdo/blob/main/docs/DEVELOPMENT.md)
