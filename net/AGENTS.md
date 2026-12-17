<!-- marqdo:repo-conventions v1 -->
# AGENTS.md — std-net

全局规范唯一来源：[marqdo 仓库开发规范](https://github.com/cflmy/marqdo/blob/main/docs/REPOSITORY-CONVENTIONS.md)。本文件只写本仓边界，不复制全局规范或合同正文。

## 1. 本仓定位与唯一权威

- catalog ID：`std-net`；父级：`marqdo-std`；角色：stdlib；状态：active。
- 职责/本仓拥有：受控、有界的 TCP / TLS 网络字节流薄封装（端点解析校验、打开/读写/关闭与预算截断保护）；唯一模块源码 `modules/net.mq.md`。
- 本仓不拥有：CLI 底层 socket/TLS 资源与 `--allow-net` 权限控制（归 `marqdo-cli`）、HTTP/WebSocket/MCP 上层协议（归对应扩展仓）。
- 权威输入/合同：真实 CLI `MARQDO_BIN` + 显式 `MARQDO_STDLIB_DIR` Bundle 的公开模块接口；根 Bundle 生产者。

## 2. 必做 / 禁止

| 必做 | 禁止 |
| --- | --- |
| 只在本仓职责内修改，先开本仓工单 | 实现其它仓库功能，复制 parser/实现/合同 |
| 用真实 CLI/制品与独立回环/权限负例测试 | mock、字符串检查或原型冒充真实验收/PASS |
| 依赖使用固定 SHA/摘要与显式输入 | 依赖父仓 checkout、兄弟仓相对路径、浮动分支 |
| 未运行写 `UNVERIFIED` | 伪造 entry/版本/CI 徽章/gitlink/发布资产 |
| 记录 SHA、制品摘要、平台、命令、退出码 | 提交密钥、凭证、构建产物或本地绝对路径 |
| 跨仓变更走 C2 → B2 → A2 晋升 | 自动 tag/release/合并，或直接改父仓/兄弟仓 |

- 不新增第二 catalog/manifest/lock/版本表/发布流程；不为单功能拆仓或建空壳仓。
- 不在本仓登记其它仓库后代路径；治理树最多两级 gitlink。

## 3. 构建、测试与证据

- CI/验收入口：`scripts/test.sh`（含纯端点校验、未授权零连接拒绝与本地回环 TCP 收发/超限拒绝；非交互、失败非零、不打印秘密）。
- 输入与依赖：真实 CLI `MARQDO_BIN` + 显式 `MARQDO_STDLIB_DIR` Bundle（测试使用 `std:env`）；根 Bundle 生产者。
- 交付：唯一模块源码 + 断言 + 确定性源码归档/证据（不强制二进制）。
- 证据：候选 SHA、依赖/制品 SHA-256、平台/工具链、命令与退出码、日志位置、测试范围；FAIL/UNVERIFIED 不得写成 PASS。

## 4. 工单路由

- 底层 TCP/TLS 资源与网络授权 → `marqdo-cli`；上层 HTTP/WS 协议 → 对应 `marqdo-ext-*`；Bundle 装配/路径 → 根 Bundle 生产者；网络字节流薄封装 → 本仓。
- 通用流程遵循 [智能体开发流程](https://github.com/cflmy/marqdo/blob/main/docs/DEVELOPMENT.md#智能体领取与交付工单)。
