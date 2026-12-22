
# @exec table
## 选择列

`params(数据, 列)`

**列名 = table.columns(数据)**

**结果行 = []**

**行号 = 0**

`while 行号 < 长度(数据)`

**行 = table.row(数据, 行号)**

**结果行 = list.append(结果行, [行[列]])**

**行号 = 行号 + 1**

`end`
`return 表([列名[列]], 结果行)`

## 过滤数值大于

`params(数据, 列, 阈值)`

**列名 = table.columns(数据)**

**结果行 = []**

**行号 = 0**

`while 行号 < 长度(数据)`

**行 = table.row(数据, 行号)**

`if 行[列] > 阈值`

**结果行 = list.append(结果行, 行)**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**行号 = 行号 + 1**

`end`
`return 表(列名, 结果行)`

## 插入有序

`params(已排序, 行, 列)`

**新列表 = []**

**已插入 = false**

**下标 = 0**

`while 下标 < 长度(已排序)`

**当前行 = 已排序[下标]**

`if not 已插入 and 当前行[列] > 行[列]`

**新列表 = list.append(新列表, 行)**

**新列表 = list.append(新列表, 当前行)**

**已插入 = true**

`else`
`if true`

**新列表 = list.append(新列表, 当前行)**

`end`
`end`
**下标 = 下标 + 1**

`end`
`if not 已插入`

**新列表 = list.append(新列表, 行)**

`else`
`if true`

**忽略 = 0**

`end`
`end`
`return 新列表`

## 排序

`params(数据, 列)`

**列名 = table.columns(数据)**

**行数 = 长度(数据)**

**已排序 = []**

**下标 = 0**

`while 下标 < 行数`

**已排序 = 插入有序(已排序, table.row(数据, 下标), 列)**

**下标 = 下标 + 1**

`end`
`return 表(列名, 已排序)`

## 追加行

`params(数据, 行)`

**列名 = table.columns(数据)**

**所有行 = []**

**行号 = 0**

`while 行号 < 长度(数据)`

**所有行 = list.append(所有行, table.row(数据, 行号))**

**行号 = 行号 + 1**

`end`
`return 表(列名, list.append(所有行, 行))`

## 设置单元格

`params(数据, 目标行, 目标列, 值)`

**列名 = table.columns(数据)**

**新行表 = []**

**行号 = 0**

`while 行号 < 长度(数据)`

**行 = table.row(数据, 行号)**

`if 行号 == 目标行`

**新行 = []**

**列号 = 0**

`while 列号 < 长度(行)`

`if 列号 == 目标列`

**新行 = list.append(新行, 值)**

`else`
`if true`

**新行 = list.append(新行, 行[列号])**

`end`
`end`
**列号 = 列号 + 1**

`end`
**新行表 = list.append(新行表, 新行)**

`else`
`if true`

**新行表 = list.append(新行表, 行)**

`end`
`end`
**行号 = 行号 + 1**

`end`
`return 表(列名, 新行表)`

## 连接

`params(左, 右, 左列, 右列)`

**表头 = list.concat(table.columns(左), table.columns(右))**

**结果行 = []**

**左行号 = 0**

`while 左行号 < 长度(左)`

**左行 = table.row(左, 左行号)**

**键 = 左行[左列]**

**右行号 = 0**

`while 右行号 < 长度(右)`

**右行 = table.row(右, 右行号)**

`if 右行[右列] == 键`

**结果行 = list.append(结果行, list.concat(左行, 右行))**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**右行号 = 右行号 + 1**

`end`
**左行号 = 左行号 + 1**

`end`
`return 表(表头, 结果行)`

## 分组

`params(数据, 键列, 值列)`

**结果 = {}**

**行号 = 0**

`while 行号 < 长度(数据)`

**行 = table.row(数据, 行号)**

**键 = 行[键列]**

**当前 = map.get(结果, 键)**

**列表 = []**

`if map.has(结果, 键)`

**列表 = 当前**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**列表 = list.append(列表, 行[值列])**

**结果 = map.set(结果, 键, 列表)**

**行号 = 行号 + 1**

`end`
`return 结果`

## 比较族

`params(值)`

返回可用于排序的值类型族：number（Int/Float）或 text（Text）；其余返回空串表示不可排序。

**类别 = 类型(值)**

`if 类别 == "Int" or 类别 == "Float"`

`return "number"`

`end`
`if 类别 == "Text"`

`return "text"`

`end`
`return ""`

## 插入有序项

`params(已排序, 项)`

**新列表 = []**

**已插入 = false**

**下标 = 0**

`while 下标 < 长度(已排序)`

**当前 = 已排序[下标]**

`if not 已插入 and 当前 > 项`

**新列表 = list.append(新列表, 项)**

**新列表 = list.append(新列表, 当前)**

**已插入 = true**

`else`
`if true`

**新列表 = list.append(新列表, 当前)**

`end`
`end`
**下标 = 下标 + 1**

`end`
`if not 已插入`

**新列表 = list.append(新列表, 项)**

`end`
`return 新列表`

## 排序列表

`params(列表)`

对同类型可比较元素（全为文本或全为数值）执行稳定升序排序，返回 {ok: true, value: List}。
非列表返回 table.invalid_list，混合类型或不可比较元素返回 table.incomparable_items。

`if 类型(列表) != "List"`

`return {ok: false, code: "table.invalid_list", message: "输入必须是 List"}`

`end`
`if 长度(列表) == 0`

`return {ok: true, value: []}`

`end`
**首族 = 比较族(列表[0])**

`if 首族 == ""`

`return {ok: false, code: "table.incomparable_items", message: "列表元素仅支持全为文本或全为数值", index: 0}`

`end`
**已排序 = []**

**下标 = 0**

`while 下标 < 长度(列表)`

**项 = 列表[下标]**

`if 比较族(项) != 首族`

`return {ok: false, code: "table.incomparable_items", message: "第 " + 文本(下标) + " 项类型与首项不兼容，无法排序", index: 下标}`

`end`
**已排序 = 插入有序项(已排序, 项)**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: 已排序}`

## 插入有序记录

`params(已排序, 记录, 字段)`

**新列表 = []**

**已插入 = false**

**下标 = 0**

**目标键 = map.get(记录, 字段)**

`while 下标 < 长度(已排序)`

**当前 = 已排序[下标]**

`if not 已插入 and map.get(当前, 字段) > 目标键`

**新列表 = list.append(新列表, 记录)**

**新列表 = list.append(新列表, 当前)**

**已插入 = true**

`else`
`if true`

**新列表 = list.append(新列表, 当前)**

`end`
`end`
**下标 = 下标 + 1**

`end`
`if not 已插入`

**新列表 = list.append(新列表, 记录)**

`end`
`return 新列表`

## 按字段排序

`params(记录列表, 字段)`

按给定字段名对 Map 记录列表执行稳定升序排序，返回 {ok: true, value: List<Map>}。
所有记录必须包含该字段且字段值同为文本或同为数值；缺字段返回 table.missing_field。

`if 类型(记录列表) != "List"`

`return {ok: false, code: "table.invalid_list", message: "记录列表必须是 List"}`

`end`
`if 类型(字段) != "Text" or 字段 == ""`

`return {ok: false, code: "table.invalid_field", message: "字段名必须是非空文本"}`

`end`
`if 长度(记录列表) == 0`

`return {ok: true, value: []}`

`end`
**首族 = ""**

**已排序 = []**

**下标 = 0**

`while 下标 < 长度(记录列表)`

**记录 = 记录列表[下标]**

`if 类型(记录) != "Map"`

`return {ok: false, code: "table.invalid_record", message: "第 " + 文本(下标) + " 项必须是 Map", index: 下标}`

`end`
`if not map.has(记录, 字段)`

`return {ok: false, code: "table.missing_field", message: "第 " + 文本(下标) + " 条记录缺少字段: " + 字段, index: 下标, field: 字段}`

`end`
**当前族 = 比较族(map.get(记录, 字段))**

`if 当前族 == ""`

`return {ok: false, code: "table.incomparable_items", message: "第 " + 文本(下标) + " 条记录的字段值不可排序", index: 下标, field: 字段}`

`end`
`if 首族 == ""`

**首族 = 当前族**

`else`
`if 当前族 != 首族`

`return {ok: false, code: "table.incomparable_items", message: "第 " + 文本(下标) + " 条记录的字段类型与首条不一致", index: 下标, field: 字段}`

`end`
`end`
**已排序 = 插入有序记录(已排序, 记录, 字段)**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: 已排序}`

## 切片

`params(列表, 起点, 终点 = None)`

按 0 基半开区间 [起点, 终点) 截取列表（起点、终点须为非负整数且起点不大于终点，超界截断到列表长度）。
旧版 table.put 的 1 基路径索引需在调用方改写为 0 基坐标。

`if 类型(列表) != "List"`

`return {ok: false, code: "table.invalid_list", message: "输入必须是 List"}`

`end`
`if 类型(起点) != "Int" or 起点 < 0`

`return {ok: false, code: "table.invalid_index", message: "起点必须是非负整数（0 基索引）"}`

`end`
**实际终 = 长度(列表)**

`if 终点 != None`

`if 类型(终点) != "Int" or 终点 < 0`

`return {ok: false, code: "table.invalid_index", message: "终点必须是非负整数或 None（0 基索引）"}`

`end`
**实际终 = 终点**

`end`
`if 起点 > 实际终`

`return {ok: false, code: "table.invalid_index", message: "起点不能大于终点"}`

`end`
`if 实际终 > 长度(列表)`

**实际终 = 长度(列表)**

`end`
**结果 = []**

**下标 = 起点**

`while 下标 < 实际终`

**结果 = list.append(结果, 列表[下标])**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: 结果}`

## 校验表头唯一

`params(列名列表)`

检查表头是否存在重复列名。

`外下标 = 0`

`while 外下标 < 长度(列名列表)`

`当前名 = 列名列表[外下标]`

`内下标 = 外下标 + 1`

`while 内下标 < 长度(列名列表)`

`if 列名列表[内下标] == 当前名`

`return {ok: false, code: "table.duplicate_column", message: "表头存在重复列名: " + 当前名, column_name: 当前名}`

`end`
`内下标 = 内下标 + 1`

`end`
`外下标 = 外下标 + 1`

`end`
`return {ok: true, value: 列名列表}`

## 查找唯一列

`params(列名列表, 目标列)`

校验表头唯一并查找指定列名对应的 0 基列下标。

`if 类型(目标列) != "Text" or 目标列 == ""`

`return {ok: false, code: "table.invalid_column", message: "列名必须是非空文本"}`

`end`
`唯一 = 校验表头唯一(列名列表)`

`if not 唯一.ok`

`return 唯一`

`end`
`下标 = 0`

`while 下标 < 长度(列名列表)`

`if 列名列表[下标] == 目标列`

`return {ok: true, value: 下标}`

`end`
`下标 = 下标 + 1`

`end`
`return {ok: false, code: "table.unknown_column", message: "表格不存在列名: " + 目标列, column_name: 目标列, columns: 列名列表}`

## 构造行记录

`params(列名列表, 行)`

`记录对象 = {}`

`列号 = 0`

`while 列号 < 长度(列名列表)`

`记录对象 = map.set(记录对象, 列名列表[列号], 行[列号])`

`列号 = 列号 + 1`

`end`
`return 记录对象`

## 记录

`params(数据, 行号)`

将指定 0 基行转换为按列名访问的 Map。

`if 类型(数据) != "Table"`

`return {ok: false, code: "table.invalid_table", message: "输入必须是 Table"}`

`end`
`if 类型(行号) != "Int" or 行号 < 0`

`return {ok: false, code: "table.invalid_index", message: "行号必须是非负整数（0 基索引）"}`

`end`
`行数 = 长度(数据)`

`if 行号 >= 行数`

`return {ok: false, code: "table.out_of_range", message: "行号 " + 文本(行号) + " 超出表格行数 " + 文本(行数), index: 行号, row_count: 行数}`

`end`
`列名 = table.columns(数据)`

`唯一 = 校验表头唯一(列名)`

`if not 唯一.ok`

`return 唯一`

`end`
`return {ok: true, value: 构造行记录(列名, table.row(数据, 行号))}`

## 记录集

`params(数据)`

将整张表格转换为 List of Maps。

`if 类型(数据) != "Table"`

`return {ok: false, code: "table.invalid_table", message: "输入必须是 Table"}`

`end`
`列名 = table.columns(数据)`

`唯一 = 校验表头唯一(列名)`

`if not 唯一.ok`

`return 唯一`

`end`
`结果 = []`

`行号 = 0`

`while 行号 < 长度(数据)`

`结果 = list.append(结果, 构造行记录(列名, table.row(数据, 行号)))`

`行号 = 行号 + 1`

`end`
`return {ok: true, value: 结果}`

## 取列

`params(数据, 列名)`

按列名获取整列数据列表。

`if 类型(数据) != "Table"`

`return {ok: false, code: "table.invalid_table", message: "输入必须是 Table"}`

`end`
`定位 = 查找唯一列(table.columns(数据), 列名)`

`if not 定位.ok`

`return 定位`

`end`
`列下标 = 定位.value`

`结果 = []`

`行号 = 0`

`while 行号 < 长度(数据)`

`结果 = list.append(结果, table.cell(数据, 行号, 列下标))`

`行号 = 行号 + 1`

`end`
`return {ok: true, value: 结果}`

## 取值

`params(数据, 行号, 列名)`

按 0 基行号与列名访问单个单元格值。

`if 类型(数据) != "Table"`

`return {ok: false, code: "table.invalid_table", message: "输入必须是 Table"}`

`end`
`if 类型(行号) != "Int" or 行号 < 0`

`return {ok: false, code: "table.invalid_index", message: "行号必须是非负整数（0 基索引）"}`

`end`
`行数 = 长度(数据)`

`if 行号 >= 行数`

`return {ok: false, code: "table.out_of_range", message: "行号 " + 文本(行号) + " 超出表格行数 " + 文本(行数), index: 行号, row_count: 行数}`

`end`
`定位 = 查找唯一列(table.columns(数据), 列名)`

`if not 定位.ok`

`return 定位`

`end`
`return {ok: true, value: table.cell(数据, 行号, 定位.value)}`

