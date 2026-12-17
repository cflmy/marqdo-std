# 准入评估：Base64/Base32/Hex

Date: 2026-11-30. Issue: [`marqdo-std-encoding#1`](https://github.com/cflmy/marqdo-std/issues).
Catalog state: `planned`（本仓仍是 planned，不登记 `entry`，不计入完成率）。

## 现状事实（可复现）

```text
$ git ls-files modules tests
modules/README.md
tests/README.md
```

本仓当前没有可执行模块或断言；catalog 中 `std-encoding` 的 `requires` 是设计输入，
不是已实现依赖。父仓根 catalog 未登记本仓 `entry`，默认 Bundle 不包含本仓模块。

## 消费者证据

在当前生态源码中搜索公开导入/依赖声明：

```sh
grep -rn "std:encoding\|std-encoding" --include=*.mq.md --include=*.yaml extensions stdlib tools
```

结果：没有真实消费者声明 `std` 导入或依赖（HTTP 的 README 明确说明使用现行
通用资源/字节流能力，不提供 `std:net/http`）。因此不满足“至少一个真实领域先有
最小复现与预期”的准入启动条件。

## 决策

**保持 planned，不激活、不实现第二套公共实现。** 不创建入口、不登记 Bundle、
不新增跨仓依赖。理由：

1. 没有真实消费者用例证明默认基础发行需要该公共接口；
2. 现行通用 Value/控制流（encoding:字节编码）在已知文稿中足够，新增薄封装会扩大语言/宿主面；
3. 本仓职责（Base64/Base32/Hex）尚未出现独立维护者或第二产品消费证据。

## 重新评估触发条件

- 至少一个真实领域（例如 HTTP/Crypto/AI）提交同候选用例，证明现行能力不足并需要
  默认发行提供共享实现；
- 该用例包含最小复现、期望、失败语义与制品身份（CLI/Bundle SHA、平台、命令）；
- 若需要新 Value/运行错误/Host 能力，先由 CLI 通过 ADR；本仓只跟进模块实现；
- 激活时补齐真实 `entry`、正反例、独立 CI 与 Bundle 组合验收。

在此之前本仓保持 planned；本评估不声称实现、发布或验收完成。
