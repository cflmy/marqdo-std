# 原生表格访问设计规范

> 状态：**current**（2026-12-22）。本规范描述 Marqdo 3.x 三层原生表格访问架构的标准库契约与使用方式；底层运行时原语以 [`cli/spec/document-access.md`](../../cli/spec/document-access.md) 与 [ADR-0081](../../cli/docs/adr/0081-document-table-and-caller-access.md) 为权威来源。

## 1. 架构总览

原生 Markdown GFM 表格保持纯文档形态，不引入新语法、不自动声明变量、不自动执行单元格内容。访问链路复用编译器已经解析好的 AST，分为三层：

```mermaid
flowchart LR
    A["Markdown 原生 GFM 表格"] --> B["Markdown AST (Table / Row / Cell)"]
    B --> C["document_snapshot 提取 DocumentTable"]
    C --> D["document.table / document.caller"]
    D --> E["std:data/table 读取与按类型读取"]
    E --> F["std:collections/table 记录与集合操作"]
    F --> G["业务计算与结果输出"]
    F --> H["std:data/table 转GFM 序列化"]
```

### 职责划分

| 模块 | 职责 |
| --- | --- |
| `document.table` / `document.caller`（CLI 运行时） | 从已装载文档 AST 快照只读提取 `Table`（全部单元格保留 `Text`），并提供逻辑调用模块身份 |
| `std:data/table` | 按锚点/相对路径/规范模块引用读取表格、显式列类型转换（`按类型读取`）、记录/列/值委托入口与 GFM 输出（`转GFM`） |
| `std:collections/table` | 记录/记录集/取列/取值访问，以及选列、过滤、排序、分组、连接、追加行、设置单元格、切片 |
| `std:math`（后续） | 聚合统计、数学计算 |
| `marqdo-view`（后续） | 表格渲染、交互和可视化 |
| `marqdo-knowledge`（后续） | 表格索引、列名检索和来源追踪 |

## 2. 引用目标解析规则

`std:data/table.读取(目标, 序号 = None, 期望摘要 = None)` 的 `目标` 参数为非空 `Text`（否则返回 `table.invalid_reference`）。库内部通过 `document.caller().caller_module` 获取调用方逻辑模块身份，即使经过库内部多层辅助函数调用也不会误用标准库自身模块。

| 目标写法 | 解析结果 |
| --- | --- |
| `"#采购清单"` | 调用方模块的锚点 `采购清单` |
| `"采购清单"` | 调用方模块的锚点 `采购清单`（或规范单元 ID） |
| `"#"` | 调用方模块的文档根节点 |
| `"warehouse.mq.md#商品清单"` | 与调用方同目录、同包实例的 `warehouse.mq.md` 锚点 `商品清单` |
| `"./warehouse.mq.md#商品清单"` | 同上（规范化去除 `.`） |
| `"../shared/warehouse.mq.md#商品清单"` | 相对调用方目录向上解析（不得越出包根目录，否则返回 `table.outside_scope`） |
| `"root:demo@0.1.0::warehouse.mq.md#商品清单"` | 含 `::` 的规范模块 ID，直接传给 `document.table` |

绝对路径（以 `/` 开头）或通过 `..` 逃逸包根的路径均被拒绝，返回 `{ok: false, code: "table.outside_scope", message: ...}`。

## 3. 标准库公开接口

所有新增接口均返回统一的结果 Map：`{ok: true, value: ...}` 或 `{ok: false, code: ..., message: ...}`，预期数据错误不导致运行时崩溃。

### 3.1 `std:collections/table`

保留既有集合函数不变，新增四个按列名/行号访问的原语：

| 函数 | 参数 | 返回值 / 错误码 |
| --- | --- | --- |
| `记录(数据, 行号)` | `Table`, 0 基非负 `Int` | `{ok: true, value: Map<列名, 单元格>}`；错误：`table.invalid_table`、`table.invalid_index`、`table.out_of_range`（含 `index`、`row_count`）、`table.duplicate_column`（含 `column_name`） |
| `记录集(数据)` | `Table` | `{ok: true, value: List<Map<列名, 单元格>>}`；错误：`table.invalid_table`、`table.duplicate_column` |
| `取列(数据, 列名)` | `Table`, 非空 `Text` | `{ok: true, value: List}`；错误：`table.invalid_table`、`table.invalid_column`、`table.duplicate_column`、`table.unknown_column`（含可用 `columns`） |
| `取值(数据, 行号, 列名)` | `Table`, 0 基非负 `Int`, 非空 `Text` | `{ok: true, value: 单元格}`；错误：同上 |

### 3.2 `std:data/table`

保留既有 `连接片段`、`连接行`、`转义单元格`、`转GFM` 不变，新增以下入口：

| 函数 | 参数 | 返回值 / 错误码 |
| --- | --- | --- |
| `读取(目标, 序号 = None, 期望摘要 = None)` | `Text`, 可选 0 基 `Int`/`None`, 可选 `Text`/`None` | 成功返回 `{ok: true, value: Table, module, unit, anchors, source_digest, index, table_count, span, alignments}`；失败原样透传 `document.*` 或返回 `table.invalid_reference` / `table.outside_scope` |
| `按类型读取(目标, 类型声明, 序号 = None, 期望摘要 = None)` | 同上 + `Map<列名, 类型名>` | 同 `读取`，但 `value` 为按声明转换后的 `Table`；错误见 §4 |
| `记录(数据, 行号)` | 委托 `std:collections/table.记录` | 单一实现，不复制逻辑 |
| `记录集(数据)` | 委托 `std:collections/table.记录集` | 单一实现，不复制逻辑 |
| `取列(数据, 列名)` | 委托 `std:collections/table.取列` | 单一实现，不复制逻辑 |
| `取值(数据, 行号, 列名)` | 委托 `std:collections/table.取值` | 单一实现，不复制逻辑 |

## 4. 显式类型转换规则（`按类型读取`）

默认 `读取` 不做任何自动类型推断，所有单元格保持原始 `Text`（例如学号 `"001"` 不会变成 `1`）。

`按类型读取` 接受 `类型声明` Map，值必须属于以下四种显式类型之一（未在 `类型声明` 中列出的列保持 `"Text"`）：

| 声明类型 | 校验与转换规则 |
| --- | --- |
| `"Text"` | 保留原始文本，不去除前导零、不做隐式转换 |
| `"Int"` | 去除首尾空白后须为 `[+-]?[0-9]+`，再调用 `整数(...)` |
| `"Float"` | 去除首尾空白后须为有限十进制或科学计数法数字（`[+-]?([0-9]+(\.[0-9]+)?|\.[0-9]+)([eE][+-]?[0-9]+)?`），拒绝 `NaN`/`inf` 与非数字文本，再调用 `小数(...)` |
| `"Bool"` | 去除首尾空白后须精确为 `"true"` 或 `"false"` |

校验在调用 `整数`/`小数` 前以纯码点规则完成，因此非法单元格不会触发致命 `RuntimeError`，而是返回结构化错误：

- `table.invalid_schema`：`类型声明` 不是 Map。
- `table.unsupported_type`：声明了不支持的类型名（含 `column_name`、`declared_type`）。
- `table.duplicate_column`：表头存在重复列名（含 `column_name`）。
- `table.unknown_column`：`类型声明` 中包含表格不存在的列名（含 `column_name`、`columns`）。
- `table.type_mismatch`：某单元格无法按声明类型解析，返回：
  ```json
  {
    "ok": false,
    "code": "table.type_mismatch",
    "message": "学生成绩，第 3 行，第 3 列（成绩）：期望类型 Int，实际内容 \"优秀\"",
    "target": "#学生成绩",
    "module": "root:demo@0.1.0::index.mq.md",
    "unit": "root:demo@0.1.0::index.mq.md#学生成绩",
    "index": 0,
    "row": 3,
    "column": 3,
    "column_name": "成绩",
    "expected_type": "Int",
    "actual": "优秀",
    "span": {"start": 120, "end": 240}
  }
  ```
  其中 `row` 和 `column` 为面向作者的 1 基坐标（`row` 为数据行序号，不含表头）。

## 5. 示例

### 5.1 本月采购预算核算

````markdown
---
import:
  表格: "std:data/table"
---

# @knowledge 本月采购预算

本月实验室需要采购以下物品，预算为 500 元。

## 采购清单

| 物品 | 单价 | 数量 |
| --- | ---: | ---: |
| 电阻 | 2 | 30 |
| 电容 | 3 | 20 |
| 稳压芯片 | 12 | 10 |
| PCB | 15 | 5 |

# @exec 预算核算

## main

**读取结果 = 表格.读取("#采购清单")**

`if not 读取结果.ok`

`return 读取结果`

`end`
**清单 = 读取结果.value**

**预算 = 500**

**总价 = 0**

**行号 = 0**

`while 行号 < 长度(清单)`

**物品结果 = 表格.记录(清单, 行号)**

`if not 物品结果.ok`

`return 物品结果`

`end`
**物品 = 物品结果.value**

`单价 = 整数(物品["单价"])`

`数量 = 整数(物品["数量"])`

`总价 = 总价 + 单价 * 数量`

**行号 = 行号 + 1**

`end`
**剩余预算 = 预算 - 总价**

`return 剩余预算`
````

预期结果：`185`（500 - (2×30 + 3×20 + 12×10 + 15×5) = 500 - 315 = 185）。

### 5.2 学生成绩显式类型读取

```marqdo
**类型声明 = {"学号": "Text", "成绩": "Int", "是否通过": "Bool"}**

**学生结果 = 表格.按类型读取("#学生成绩", 类型声明)**
```

学号 `"001"` 保持文本 `"001"`；成绩若为 `"优秀"`，第 3 数据行第 3 列返回 `table.type_mismatch`：

```text
学生成绩，第 3 行，第 3 列（成绩）：期望类型 Int，实际内容 "优秀"
```

## 6. 后续规划（不在本阶段）

- 基于另一张 Markdown 表格的模式声明读取（`按模式读取`）。
- 文档资源引用 `ref("#锚点")` 在多资源同节消歧语义确定后的统一支持。
- `std:math` 聚合统计、`marqdo-view` 表格交互渲染、`marqdo-knowledge` 表格索引与列检索。
