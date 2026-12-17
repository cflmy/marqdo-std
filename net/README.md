# marqdo-std-net

本仓负责受控、有界的 TCP / TLS 网络字节流薄封装（`std:net`）。当前状态为 `active`。

## 模块与入口

- `modules/net.mq.md`：对外发布的唯一模块源码（冻结发布路径 `net.mq.md`）。
- `tests/`：独立验收用的纯端点/参数校验（`net-pure.mq.md`）与本地回环/未授权拒绝用例（`net-loopback.mq.md`）。
- `scripts/test.sh`：独立 CI/验收入口，需显式传入 `MARQDO_BIN` 与包含 `net.mq.md` 的 `MARQDO_STDLIB_DIR`。

## 依赖与平台

- 依赖已验证的 `marqdo` CLI（`resource.open("tcp"|"tls", ...)` 与 `--allow-net` 权限边界）与默认 Stdlib Bundle（测试使用 `std:env`）。

[仓库规范](https://github.com/cflmy/marqdo/blob/main/docs/REPOSITORY-CONVENTIONS.md) · [开发流程](https://github.com/cflmy/marqdo/blob/main/docs/DEVELOPMENT.md)
