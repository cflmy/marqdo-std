---
import:
  col_table: "../collections/table.mq.md"
---

# @exec table
## 连接片段

`params(片段)`

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(片段)`

`if 下标 > 0`

**结果 = 结果 + " | "**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**结果 = 结果 + 片段[下标]**

**下标 = 下标 + 1**

`end`
`return 结果`

## 连接行

`params(行列表)`

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(行列表)`

`if 下标 > 0`

**结果 = 结果 + "\n"**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**结果 = 结果 + 行列表[下标]**

**下标 = 下标 + 1**

`end`
`return 结果`

## 转义单元格

`params(值)`

**文本值 = 文本(值)**

**点 = text.codepoints(文本值)**

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(点)`

`if 点[下标] == 124`

**结果 = 结果 + text.from_codepoint(92) + "|"**

`else`
`if 点[下标] == 10 or 点[下标] == 13`

**结果 = 结果 + " "**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(点[下标])**

`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 转GFM

`params(数据)`

**列名 = table.columns(数据)**

**表头 = []**

**下标 = 0**

`while 下标 < 长度(列名)`

**表头 = list.append(表头, 转义单元格(列名[下标]))**

**下标 = 下标 + 1**

`end`
**行列表 = []**

**行列表 = list.append(行列表, "| " + 连接片段(表头) + " |")**

**分隔 = []**

**下标 = 0**

`while 下标 < 长度(列名)`

**分隔 = list.append(分隔, "---")**

**下标 = 下标 + 1**

`end`
**行列表 = list.append(行列表, "| " + 连接片段(分隔) + " |")**

**行号 = 0**

`while 行号 < 长度(数据)`

**行 = table.row(数据, 行号)**

**单元格 = []**

**列号 = 0**

`while 列号 < 长度(行)`

**单元格 = list.append(单元格, 转义单元格(行[列号]))**

**列号 = 列号 + 1**

`end`
**行列表 = list.append(行列表, "| " + 连接片段(单元格) + " |")**

**行号 = 行号 + 1**

`end`
`return 连接行(行列表)`

## 片段文本

`params(点, 起, 止)`

`结果 = ""`

`下标 = 起`

`while 下标 < 止`

`结果 = 结果 + text.from_codepoint(点[下标])`

`下标 = 下标 + 1`

`end`
`return 结果`

## 是空白码点

`params(码点)`

`return 码点 == 32 or 码点 == 9 or 码点 == 10 or 码点 == 13`

## 是数字码点

`params(码点)`

`return 码点 >= 48 and 码点 <= 57`

## 去首尾空白

`params(原文)`

`点 = text.codepoints(原文)`

`起 = 0`

`止 = 长度(点)`

`while 起 < 止 and 是空白码点(点[起])`

`起 = 起 + 1`

`end`
`while 止 > 起 and 是空白码点(点[止 - 1])`

`止 = 止 - 1`

`end`
`return 片段文本(点, 起, 止)`

## 查找字符

`params(点, 目标码点)`

`下标 = 0`

`while 下标 < 长度(点)`

`if 点[下标] == 目标码点`

`return 下标`

`end`
`下标 = 下标 + 1`

`end`
`return -1`

## 查找双冒号

`params(点)`

`下标 = 0`

`while 下标 + 1 < 长度(点)`

`if 点[下标] == 58 and 点[下标 + 1] == 58`

`return 下标`

`end`
`下标 = 下标 + 1`

`end`
`return -1`

## 切分斜杠

`params(原文)`

`点 = text.codepoints(原文)`

`片段列表 = []`

`起 = 0`

`下标 = 0`

`while 下标 < 长度(点)`

`if 点[下标] == 47`

`片段列表 = list.append(片段列表, 片段文本(点, 起, 下标))`

`起 = 下标 + 1`

`end`
`下标 = 下标 + 1`

`end`
`return list.append(片段列表, 片段文本(点, 起, 长度(点)))`

## 去掉末项

`params(列表)`

`结果 = []`

`下标 = 0`

`while 下标 + 1 < 长度(列表)`

`结果 = list.append(结果, 列表[下标])`

`下标 = 下标 + 1`

`end`
`return 结果`

## 连接斜杠

`params(片段列表)`

`结果 = ""`

`下标 = 0`

`while 下标 < 长度(片段列表)`

`if 下标 > 0`

`结果 = 结果 + "/"`

`end`
`结果 = 结果 + 片段列表[下标]`

`下标 = 下标 + 1`

`end`
`return 结果`

## 规范相对路径

`params(调用模块, 相对路径)`

`相对点 = text.codepoints(相对路径)`

`if 长度(相对点) == 0`

`return {ok: false, code: "table.invalid_reference", message: "表格引用路径不能为空"}`

`end`
`if 相对点[0] == 47`

`return {ok: false, code: "table.outside_scope", message: "表格引用路径不能是绝对路径: " + 相对路径}`

`end`
`模块点 = text.codepoints(调用模块)`

`冒号位 = 查找双冒号(模块点)`

`实例 = "root:default"`

`模块路径 = 调用模块`

`if 冒号位 >= 0`

`实例 = 片段文本(模块点, 0, 冒号位)`

`模块路径 = 片段文本(模块点, 冒号位 + 2, 长度(模块点))`

`end`
`基准段 = 去掉末项(切分斜杠(模块路径))`

`相对段 = 切分斜杠(相对路径)`

`目录 = 基准段`

`下标 = 0`

`while 下标 < 长度(相对段)`

`段 = 相对段[下标]`

`if 段 == "" or 段 == "."`

`忽略 = 0`

`else`
`if 段 == ".."`

`if 长度(目录) == 0`

`return {ok: false, code: "table.outside_scope", message: "表格引用路径越出包根目录: " + 相对路径}`

`end`
`目录 = 去掉末项(目录)`

`else`
`目录 = list.append(目录, 段)`

`end`
`end`
`下标 = 下标 + 1`

`end`
`if 长度(目录) == 0`

`return {ok: false, code: "table.invalid_reference", message: "表格引用路径不能为空: " + 相对路径}`

`end`
`return {ok: true, value: 实例 + "::" + 连接斜杠(目录)}`

## 解析目标

`params(目标, 调用模块)`

`if 类型(目标) != "Text" or 目标 == ""`

`return {ok: false, code: "table.invalid_reference", message: "表格引用目标必须是非空文本"}`

`end`
`点 = text.codepoints(目标)`

`井号位 = 查找字符(点, 35)`

`if 井号位 == -1`

`return {ok: true, module: 调用模块, unit: 目标}`

`end`
`if 井号位 == 0`

`锚点 = 片段文本(点, 1, 长度(点))`

`if 锚点 == ""`

`return {ok: true, module: 调用模块, unit: "#"}`

`end`
`return {ok: true, module: 调用模块, unit: 锚点}`

`end`
`前缀 = 片段文本(点, 0, 井号位)`

`锚点 = 片段文本(点, 井号位 + 1, 长度(点))`

`单元 = 锚点`

`if 单元 == ""`

`单元 = "#"`

`end`
`前缀点 = text.codepoints(前缀)`

`if 查找双冒号(前缀点) >= 0`

`return {ok: true, module: 前缀, unit: 单元}`

`end`
`规范 = 规范相对路径(调用模块, 前缀)`

`if not 规范.ok`

`return 规范`

`end`
`return {ok: true, module: 规范.value, unit: 单元}`

## 读取

`params(目标, 序号 = None, 期望摘要 = None)`

按文档锚点、相对路径或规范模块引用只读获取 GFM 表格（全部单元格保留 Text）。

`调用信息 = document.caller()`

`解析 = 解析目标(目标, 调用信息.caller_module)`

`if not 解析.ok`

`return 解析`

`end`
`结果 = document.table(解析.module, 解析.unit, 序号, 期望摘要)`

`if not 结果.ok`

`return 结果`

`end`
`return {ok: true, value: 结果.table, module: 结果.module, unit: 结果.unit, anchors: 结果.anchors, source_digest: 结果.source_digest, index: 结果.index, table_count: 结果.table_count, span: 结果.span, alignments: 结果.alignments}`

## 校验整数文本

`params(去空)`

`点 = text.codepoints(去空)`

`if 长度(点) == 0`

`return false`

`end`
`下标 = 0`

`if 点[下标] == 43 or 点[下标] == 45`

`下标 = 下标 + 1`

`end`
`if 下标 >= 长度(点)`

`return false`

`end`
`while 下标 < 长度(点)`

`if not 是数字码点(点[下标])`

`return false`

`end`
`下标 = 下标 + 1`

`end`
`return true`

## 校验有限小数文本

`params(去空)`

`点 = text.codepoints(去空)`

`总长 = 长度(点)`

`if 总长 == 0`

`return false`

`end`
`下标 = 0`

`if 点[下标] == 43 or 点[下标] == 45`

`下标 = 下标 + 1`

`end`
`整数起 = 下标`

`while 下标 < 总长 and 是数字码点(点[下标])`

`下标 = 下标 + 1`

`end`
`整数终 = 下标`

`小数起 = 下标`

`if 下标 < 总长 and 点[下标] == 46`

`下标 = 下标 + 1`

`小数起 = 下标`

`while 下标 < 总长 and 是数字码点(点[下标])`

`下标 = 下标 + 1`

`end`
`end`
`小数终 = 下标`

`if (整数终 - 整数起) + (小数终 - 小数起) == 0`

`return false`

`end`
`显式指数 = 0`

`if 下标 < 总长 and (点[下标] == 101 or 点[下标] == 69)`

`下标 = 下标 + 1`

`指数负 = false`

`if 下标 < 总长 and 点[下标] == 43`

`下标 = 下标 + 1`

`else`
`if 下标 < 总长 and 点[下标] == 45`

`指数负 = true`

`下标 = 下标 + 1`

`end`
`end`
`指数起 = 下标`

`while 下标 < 总长 and 是数字码点(点[下标])`

`if 显式指数 < 100000`

`显式指数 = 显式指数 * 10 + (点[下标] - 48)`

`end`
`下标 = 下标 + 1`

`end`
`if 下标 == 指数起`

`return false`

`end`
`if 指数负`

`显式指数 = 0 - 显式指数`

`end`
`end`
`if 下标 != 总长`

`return false`

`end`
`首非零在整数 = false`

`首非零位 = -1`

`有效串 = ""`

`扫 = 整数起`

`while 扫 < 整数终`

`码 = 点[扫]`

`if 首非零位 == -1`

`if 码 != 48`

`首非零在整数 = true`

`首非零位 = 扫`

`有效串 = text.from_codepoint(码)`

`end`
`else`
`if 长度(有效串) < 17`

`有效串 = 有效串 + text.from_codepoint(码)`

`end`
`end`
`扫 = 扫 + 1`

`end`
`扫 = 小数起`

`while 扫 < 小数终`

`码 = 点[扫]`

`if 首非零位 == -1`

`if 码 != 48`

`首非零在整数 = false`

`首非零位 = 扫`

`有效串 = text.from_codepoint(码)`

`end`
`else`
`if 长度(有效串) < 17`

`有效串 = 有效串 + text.from_codepoint(码)`

`end`
`end`
`扫 = 扫 + 1`

`end`
`if 首非零位 == -1`

`return true`

`end`
`科学指数 = 显式指数`

`if 首非零在整数`

`科学指数 = (整数终 - 首非零位 - 1) + 显式指数`

`else`
`科学指数 = (0 - (首非零位 - 小数起 + 1)) + 显式指数`

`end`
`if 科学指数 > 308`

`return false`

`end`
`if 科学指数 < 308`

`return true`

`end`
`while 长度(有效串) < 17`

`有效串 = 有效串 + "0"`

`end`
`return 有效串 <= "17976931348623157"`

## 解析单元格

`params(原值, 期望类型)`

`if 期望类型 == "Text"`

`return {ok: true, value: 原值}`

`end`
`去空 = 去首尾空白(原值)`

`if 期望类型 == "Int"`

`if 校验整数文本(去空)`

`return {ok: true, value: 整数(去空)}`

`end`
`return {ok: false}`

`end`
`if 期望类型 == "Float"`

`if 校验有限小数文本(去空)`

`return {ok: true, value: 小数(去空)}`

`end`
`return {ok: false}`

`end`
`if 期望类型 == "Bool"`

`if 去空 == "true"`

`return {ok: true, value: true}`

`end`
`if 去空 == "false"`

`return {ok: true, value: false}`

`end`
`return {ok: false}`

`end`
`return {ok: false}`

## 是支持类型

`params(类型名)`

`return 类型名 == "Text" or 类型名 == "Int" or 类型名 == "Float" or 类型名 == "Bool"`

## 按类型读取

`params(目标, 类型声明, 序号 = None, 期望摘要 = None)`

按显式列类型声明读取并转换 GFM 表格（未声明列保留 Text），非法单元格返回带 1 基行列坐标与源码位置的 table.type_mismatch。

`if 类型(类型声明) != "Map"`

`return {ok: false, code: "table.invalid_schema", message: "类型声明必须是 Map<列名, 类型名>"}`

`end`
`声明键 = map.keys(类型声明)`

`键号 = 0`

`while 键号 < 长度(声明键)`

`声明列 = 声明键[键号]`

`声明型 = map.get(类型声明, 声明列)`

`if 类型(声明型) != "Text" or not 是支持类型(声明型)`

`return {ok: false, code: "table.unsupported_type", message: "列 " + 声明列 + " 声明了不支持的类型: " + 文本(声明型), column_name: 声明列, declared_type: 声明型}`

`end`
`键号 = 键号 + 1`

`end`
`读 = 读取(目标, 序号, 期望摘要)`

`if not 读.ok`

`return 读`

`end`
`列名 = table.columns(读.value)`

`外号 = 0`

`while 外号 < 长度(列名)`

`当前名 = 列名[外号]`

`内号 = 外号 + 1`

`while 内号 < 长度(列名)`

`if 列名[内号] == 当前名`

`return {ok: false, code: "table.duplicate_column", message: "表头存在重复列名: " + 当前名, column_name: 当前名}`

`end`
`内号 = 内号 + 1`

`end`
`外号 = 外号 + 1`

`end`
`键号 = 0`

`while 键号 < 长度(声明键)`

`声明列 = 声明键[键号]`

`已找到 = false`

`列号 = 0`

`while 列号 < 长度(列名)`

`if 列名[列号] == 声明列`

`已找到 = true`

`end`
`列号 = 列号 + 1`

`end`
`if not 已找到`

`return {ok: false, code: "table.unknown_column", message: "表格不存在类型声明中的列名: " + 声明列, column_name: 声明列, columns: 列名}`

`end`
`键号 = 键号 + 1`

`end`
`显示标签 = 目标`

`if 长度(读.anchors) > 0`

`显示标签 = 读.anchors[0]`

`end`
`新行列表 = []`

`行号 = 0`

`while 行号 < 长度(读.value)`

`原行 = table.row(读.value, 行号)`

`新行 = []`

`列号 = 0`

`while 列号 < 长度(列名)`

`当前列名 = 列名[列号]`

`期望型 = "Text"`

`if map.has(类型声明, 当前列名)`

`期望型 = map.get(类型声明, 当前列名)`

`end`
`原值 = 原行[列号]`

`转换 = 解析单元格(原值, 期望型)`

`if not 转换.ok`

`消息 = 显示标签 + "，第 " + 文本(行号 + 1) + " 行，第 " + 文本(列号 + 1) + " 列（" + 当前列名 + "）：期望类型 " + 期望型 + "，实际内容 \"" + 原值 + "\""`

`return {ok: false, code: "table.type_mismatch", message: 消息, target: 目标, module: 读.module, unit: 读.unit, index: 读.index, row: 行号 + 1, column: 列号 + 1, column_name: 当前列名, expected_type: 期望型, actual: 原值, span: 读.span}`

`end`
`新行 = list.append(新行, 转换.value)`

`列号 = 列号 + 1`

`end`
`新行列表 = list.append(新行列表, 新行)`

`行号 = 行号 + 1`

`end`
`新表 = 表(列名, 新行列表)`

`return {ok: true, value: 新表, module: 读.module, unit: 读.unit, anchors: 读.anchors, source_digest: 读.source_digest, index: 读.index, table_count: 读.table_count, span: 读.span, alignments: 读.alignments}`

## 记录

`params(数据, 行号)`

委托 std:collections/table.记录，将指定 0 基行转换为按列名访问的 Map。

`return col_table.记录(数据, 行号)`

## 记录集

`params(数据)`

委托 std:collections/table.记录集，将整张表格转换为 List of Maps。

`return col_table.记录集(数据)`

## 取列

`params(数据, 列名)`

委托 std:collections/table.取列，按列名获取整列数据列表。

`return col_table.取列(数据, 列名)`

## 取值

`params(数据, 行号, 列名)`

委托 std:collections/table.取值，按 0 基行号与列名访问单个单元格值。

`return col_table.取值(数据, 行号, 列名)`
