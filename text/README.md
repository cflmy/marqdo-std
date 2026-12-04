# marqdo-std-text

本仓负责 Unicode 文本、字节值与 UTF-8，已作为 active 标准库组件接入根仓。迁移与验收证据见 [marqdo#9](https://github.com/cflmy/marqdo/issues) 和 [本仓 #1](https://github.com/cflmy/marqdo-std/issues)。

## 唯一公开入口（Bundle 根相对路径）

| 发布路径 | 公开导入 | 职责 |
| --- | --- | --- |
| `text/utf8.mq.md` | `std:text/utf8` | UTF-8 编解码的**唯一**实现 |
| `text.mq.md` | `std:text` | `utf8编码` 的公开名称，薄封装调用 `std:text/utf8`，不复制算法 |

`modules/` 保存将来 Bundle 根下的相对路径；Bundle 与 `stdlib.json` 由父仓唯一生产者生成，本仓不维护第二份官方 manifest。

## 目录

- `modules/`：对外发布的模块源码（Bundle 根相对路径）。
- `tests/`：迁移期保留的 `.mq.md` 自测源与 `tests/cases/` 期望（observation 终值、stdout、参数、环境）。
- `scripts/`：独立验收入口。

## 独立验收

只接受显式传入的已验证制品，不读取兄弟仓物理路径或浮动分支：

```sh
MARQDO_BIN=/path/to/verified/marqdo \
MARQDO_STDLIB_DIR=/path/to/installed/bundle \
scripts/test.sh
```

- `MARQDO_BIN`：真实 CLI 二进制；`MARQDO_STDLIB_DIR`：已安装且通过 manifest digest 校验、包含本仓模块的 Bundle。
- `tests/cases/*.json` 的期望值来自迁移前 CLI Bundle 基线的真实执行结果；修改期望值等于声明公开行为变化，必须单独评审。
- 测试覆盖 UTF-8 字节序列、中文/多字节/emoji、空串和边界 Memory；非法 UTF-8 行为以基线断言为准。

## 边界

本仓拥有文本和 UTF-8 的模块源码及断言。根仓依据精确 gitlink 装配唯一官方 Bundle。使用干净检出可在 Linux 生成带完整提交 SHA 的源码归档及校验文件。

```sh
scripts/package.sh "$(mktemp -d)"
```

独立 CI 在 PR、`main` 推送和手动运行时检验真实 CLI 行为与归档摘要。正式发版走生态受保护发布流程。

[生态迁移台账](https://github.com/cflmy/marqdo/blob/main/docs/MIGRATION.md) · [开发流程](https://github.com/cflmy/marqdo/blob/main/docs/DEVELOPMENT.md)
