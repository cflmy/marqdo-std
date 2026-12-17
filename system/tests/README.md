# 验收测试

`tests/*.mq.md` 是从迁移前 CLI 官方标准库自测迁入的真实测试源；`tests/cases/*.json` 固定每个测试的输入（stdin、CLI 参数、环境、所需 Bundle 模块）和期望结果（observation 终值、stdout、必要的资源事件）。进程边界用例分别覆盖未授权（`process-unauthorized`，真实 `permission.denied` 失败终态与非零 CLI 退出码）、启动失败（`process-spawn`，`process.not_found` 与 `process.permission_denied`）、非零退出（`process-nonzero`）、超时（`process-timeout`）与输出截断（`process-truncated`），均保留真实终止状态、错误码与截断标记。

运行入口是 `scripts/test.sh`，它要求显式传入 `MARQDO_BIN` 与 `MARQDO_STDLIB_DIR`。缺少制品、Bundle 缺少模块或 digest 校验失败时必须失败，不得回退到其它目录。

失败用例可设置 `expected_run_status`（`ok`、`error`、`rejected`）、`expected_cli_exit` 与 `expected_error`（按终端错误字段核对）；默认仍要求 `ok`、退出码 0 和精确的 `expected_terminal`。

期望值取自迁移前基线 Bundle（`sha256:5407d36...`）、候选 Bundle 与已验证候选 CLI 的真实执行结果；任何期望值改动都必须作为公开行为变化单独评审并记录证据。
