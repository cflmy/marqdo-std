# marqdo-std-data

本仓负责 JSON、CSV 与 GFM 数据交换。当前处于**标准库源码归位迁移**阶段：JSON/CSV 与 Table 序列化源码、断言已迁入本仓，等待父仓候选组合验收（父仓工单 [marqdo#9](https://github.com/cflmy/marqdo/issues)，本仓工单 [#1](https://github.com/cflmy/marqdo-std/issues)）。

## 唯一公开入口（Bundle 根相对路径）

| 发布路径 | 公开导入 | 职责 |
| --- | --- | --- |
| `data/json.mq.md` | `std:data/json` | 递归 JSON 解析/格式化（128 层上限、多值）；显式严格入口 `json.严格解析` 拒绝同层重复键（按解码后键比较，含转义等价）与无法表示为有限值的数字（`json.duplicate_key` / `json.non_finite_number`），普通 `json.解析` 行为不变。 |
| `data/csv.mq.md` | `std:data/csv` | 引号单行/多行 CSV 解析与格式化 |
| `data/table.mq.md` | `std:data/table` | 原生表格读取与序列化：`读取`、`按类型读取`、`记录`、`记录集`、`取列`、`取值`（委托 `std:collections/table`）、`连接片段`、`连接行`、`转义单元格`、`转GFM`；契约见 [`stdlib/docs/TABLE-ACCESS.md`](../docs/TABLE-ACCESS.md) |

**职责切分（本迁移内冻结）**：Table 值操作归 `std:collections/table`，本仓只保留序列化；不复制集合算法，不保留旧入口兼容转发。跨模块组合断言由根 Bundle 组合测试承担。

`modules/` 保存 Bundle 根相对路径；Bundle 与 `stdlib.json` 由父仓唯一生产者生成，本仓不维护第二份官方 manifest。

## 目录

- `modules/`：对外发布的模块源码。
- `tests/`：迁入的自测源与 `tests/cases/` 期望。
- `scripts/`：独立验收入口。

## 独立验收

```sh
MARQDO_BIN=/path/to/verified/marqdo \
MARQDO_STDLIB_DIR=/path/to/installed/bundle \
scripts/test.sh

# Candidate-input strict suite: requires a Bundle built from this component's
# current gitlink (the frozen ecosystem Bundle predates `json.严格解析`).
MARQDO_BIN=/path/to/verified/marqdo \
MARQDO_STDLIB_DIR=/path/to/candidate/bundle \
scripts/test-strict.sh
```

期望值取自迁移前基线 Bundle 的真实执行（JSON/CSV 分项断言、Table GFM 输出）；修改期望值等于声明公开行为变化，必须单独评审。

## 边界

不实现语言内核、Host 权限、集合算法或数据库接口；GFM 序列化只复用自身转义/连接函数。

[生态迁移台账](https://github.com/cflmy/marqdo/blob/main/docs/MIGRATION.md) · [开发流程](https://github.com/cflmy/marqdo/blob/main/docs/DEVELOPMENT.md)
