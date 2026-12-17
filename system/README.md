# marqdo-std-system

本仓负责时钟、UTC、环境、进程与随机能力。当前处于**标准库源码归位迁移**阶段：源码与断言已迁入本仓，等待父仓候选组合验收（父仓工单 [marqdo#9](https://github.com/cflmy/marqdo/issues)，本仓工单 [#1](https://github.com/cflmy/marqdo-std/issues)）。

## 唯一公开入口（Bundle 根相对路径）

| 发布路径 | 公开导入 | 职责 |
| --- | --- | --- |
| `clock.mq.md` | `std:clock` | 项目模式 Unix 毫秒 |
| `datetime.mq.md` | `std:datetime` | UTC ISO-8601 格式化/解析 |
| `env.mq.md` | `std:env` | 仅授权名称的环境读取 |
| `process.mq.md` | `std:process` | 显式授权程序、有界预算、真实终态、运行期任务句柄 |
| `random.mq.md` | `std:random` | OS 熵生成的字节/整数 |

`modules/` 保存将来 Bundle 根下的相对路径；Bundle 与 `stdlib.json` 由父仓唯一生产者生成，本仓不维护第二份官方 manifest。

## 目录

- `modules/`：对外发布的模块源码（Bundle 根相对路径）。
- `tests/`：迁入的 `.mq.md` 自测源与 `tests/cases/` 期望（observation 终值、stdout、参数、环境）。
- `scripts/`：独立验收入口。

## 独立验收

只接受显式传入的已验证制品，不读取兄弟仓物理路径或浮动分支：

```sh
MARQDO_BIN=/path/to/verified/marqdo \
MARQDO_STDLIB_DIR=/path/to/installed/bundle \
scripts/test.sh
```

- `MARQDO_BIN`：真实 CLI 二进制；`MARQDO_STDLIB_DIR`：已安装且通过 manifest digest 校验、包含本仓模块的 Bundle。
- 期望值来自迁移前基线的真实执行结果；修改期望值等于声明公开行为变化，必须单独评审。

## 边界

不实现语言内核、Host 权限、资源原语或其他标准库；`clock`/`env`/`process`/`random` 只包装现行 Host 授权请求，不接管权限或 OS 监督。`process` 的任务句柄、有界输出、超时与进程组回收都由 CLI 的同一监督器提供（ADR-0078），本仓不新增监督器；不新增 IANA 时区或密码学随机 API。

[生态迁移台账](https://github.com/cflmy/marqdo/blob/main/docs/MIGRATION.md) · [开发流程](https://github.com/cflmy/marqdo/blob/main/docs/DEVELOPMENT.md)
