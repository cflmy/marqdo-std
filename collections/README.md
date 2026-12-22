# marqdo-std-collections

本仓负责 List、Map 和 Table 的通用值操作。当前处于**标准库源码归位迁移**阶段：Table 值操作源码与断言已迁入本仓，等待父仓候选组合验收（父仓工单 [marqdo#9](https://github.com/cflmy/marqdo/issues)，本仓工单 [#1](https://github.com/cflmy/marqdo-std/issues)）。

## 唯一公开入口（Bundle 根相对路径）

| 发布路径 | 公开导入 | 职责 |
| --- | --- | --- |
| `collections/table.mq.md` | `std:collections/table` | Table 值操作与访问：选择列、过滤、插入有序、排序、追加行、设置单元格、连接、分组、排序列表、按字段排序、切片、`记录`、`记录集`、`取列`、`取值`；契约见 [`stdlib/docs/TABLE-ACCESS.md`](../docs/TABLE-ACCESS.md) |

**公开路径调整（本迁移内的库组织调整）**：原 `std:data/table` 的 Table 值操作入口迁移为 `std:collections/table`；序列化（`连接片段`/`连接行`/`转义单元格`/`转GFM`）归 `std:data/table`。不保留旧路径兼容转发，不复制第二份算法；已知消费者在同一候选内更新，跨模块组合断言由根 Bundle 组合测试承担。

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
```

期望值取自迁移前基线 Bundle 的真实 Table 输出（值操作部分）；修改期望值等于声明公开行为变化，必须单独评审。

## 边界

不实现语言内核、Host 权限或其他标准库；Table 序列化不属于本仓；不新增集合算法之外的语义。

[生态迁移台账](https://github.com/cflmy/marqdo/blob/main/docs/MIGRATION.md) · [开发流程](https://github.com/cflmy/marqdo/blob/main/docs/DEVELOPMENT.md)
