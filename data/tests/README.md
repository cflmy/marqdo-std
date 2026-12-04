# 验收测试

`tests/*.mq.md` 是迁移期保留的真实测试源；`tests/cases/*.json` 固定输入（stdin、CLI 参数、环境、所需 Bundle 模块）与期望结果（observation 终值、stdout、必要的资源事件）。

运行入口是 `scripts/test.sh`，要求显式传入 `MARQDO_BIN` 与 `MARQDO_STDLIB_DIR`。缺少制品、Bundle 缺少模块或 digest 校验失败时必须失败，不得回退到其它目录。

期望值取自迁移前基线 Bundle 的真实执行结果；修改期望值等于声明公开行为变化，必须单独评审。
