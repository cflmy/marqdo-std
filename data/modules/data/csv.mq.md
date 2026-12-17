
# @exec csv
## 成功

`params(值)`

`return {ok: true, value: 值}`

## 失败

`params(代码, 消息)`

`return {ok: false, code: 代码, message: 消息}`

## 解析行

`params(文本)`

解析单行 CSV：逗号分隔、双引号包裹、"" 表示一个字面双引号。
不处理换行、多行字段或首尾空白。未闭合引号和未加引号字段中的双引号
返回可恢复错误。

**点 = text.codepoints(文本)**

**下标 = 0**

**字段 = ""**

**字段表 = []**

**引号内 = false**

**错误 = ""**

`while 下标 < 长度(点) and 错误 == ""`

**字符 = text.from_codepoint(点[下标])**

`if 引号内 and 字符 == "\""`

`if 下标 + 1 < 长度(点) and text.from_codepoint(点[下标 + 1]) == "\""`

**`字段 = 字段 + "\""`**

**下标 = 下标 + 2**

`else`
`if true`

**引号内 = false**

**下标 = 下标 + 1**

`end`
`end`
`else`
`if 引号内`

**字段 = 字段 + 字符**

**下标 = 下标 + 1**

`else`
`if 字符 == "\""`

`if 字段 == ""`

**引号内 = true**

**下标 = 下标 + 1**

`else`
`if true`

**错误 = "csv.invalid_quote"**

`end`
`end`
`else`
`if 字符 == ","`

**字段表 = list.append(字段表, 字段)**

**字段 = ""**

**下标 = 下标 + 1**

`else`
`if true`

**字段 = 字段 + 字符**

**下标 = 下标 + 1**

`end`
`end`
`end`
`end`
`end`
`end`
`if 错误 != ""`

`return 失败(错误, "未加引号字段中出现双引号")`

`else`
`if 引号内`

`return 失败("csv.unterminated_quote", "引号未闭合")`

`end`
`end`
`return 成功(list.concat(字段表, [字段]))`

## 格式化字段

`params(文本)`

含逗号、双引号、换行或回车的字段加引号，内部双引号写成 ""。

**点 = text.codepoints(文本)**

**下标 = 0**

**需要引号 = false**

`while 下标 < 长度(点) and not 需要引号`

**码点 = 点[下标]**

`if 码点 == 34 or 码点 == 44 or 码点 == 10 or 码点 == 13`

**需要引号 = true**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**下标 = 下标 + 1**

`end`
`if not 需要引号`

`return 文本`

`end`
**`结果 = "\""`**

**下标 = 0**

`while 下标 < 长度(点)`

`if 点[下标] == 34`

**`结果 = 结果 + "\"\""`**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(点[下标])**

`end`
`end`
**下标 = 下标 + 1**

`end`
``return 结果 + "\""``

## 格式化行

`params(列表)`

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(列表)`

`if 下标 > 0`

**结果 = 结果 + ","**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**结果 = 结果 + 格式化字段(文本(列表[下标]))**

**下标 = 下标 + 1**

`end`
`return 结果`

## 解析

`params(文本)`

解析多行 CSV（逗号分隔、双引号、"" 转义、CRLF/LF 行尾，引号内可含
换行）。返回 {ok:true, value:List<List<Text>>}；未闭合引号和不合法
引号返回可恢复错误。

**点 = text.codepoints(文本)**

**下标 = 0**

**字段 = ""**

**当前行 = []**

**行 = []**

**引号内 = false**

**错误 = ""**

`while 下标 < 长度(点) and 错误 == ""`

**字符 = text.from_codepoint(点[下标])**

`if 引号内 and 字符 == "\""`

`if 下标 + 1 < 长度(点) and text.from_codepoint(点[下标 + 1]) == "\""`

**`字段 = 字段 + "\""`**

**下标 = 下标 + 2**

`else`
`if true`

**引号内 = false**

**下标 = 下标 + 1**

`end`
`end`
`else`
`if 引号内`

**字段 = 字段 + 字符**

**下标 = 下标 + 1**

`else`
`if 字符 == "\""`

`if 字段 == ""`

**引号内 = true**

**下标 = 下标 + 1**

`else`
`if true`

**错误 = "csv.invalid_quote"**

`end`
`end`
`else`
`if 字符 == ","`

**当前行 = list.append(当前行, 字段)**

**字段 = ""**

**下标 = 下标 + 1**

`else`
`if 字符 == "\n"`

**当前行 = list.append(当前行, 字段)**

**行 = list.append(行, 当前行)**

**当前行 = []**

**字段 = ""**

**下标 = 下标 + 1**

`else`
`if 字符 == "\r"`

**下标 = 下标 + 1**

`else`
`if true`

**字段 = 字段 + 字符**

**下标 = 下标 + 1**

`end`
`end`
`end`
`end`
`end`
`end`
`end`
`end`
`if 错误 != ""`

`return 失败(错误, "未加引号字段中出现双引号")`

`else`
`if 引号内`

`return 失败("csv.unterminated_quote", "引号未闭合")`

`else`
`if 字段 != "" or 长度(当前行) > 0`

**当前行 = list.append(当前行, 字段)**

**行 = list.append(行, 当前行)**

`end`
`end`
`end`
`return 成功(行)`

## 格式化

`params(行列表)`

**结果 = ""**

**行号 = 0**

`while 行号 < 长度(行列表)`

`if 行号 > 0`

**结果 = 结果 + "\n"**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**结果 = 结果 + 格式化行(行列表[行号])**

**行号 = 行号 + 1**

`end`
`return 结果`

## 校验表头

`params(表头)`

校验表头列表非空、列名均为非空文本且无重复列名。

`if 类型(表头) != "List"`

`return 失败("csv.invalid_header", "表头必须是文本列表")`

`end`
`if 长度(表头) == 0`

`return 失败("csv.empty_header", "表头不能为空")`

`end`
**已见 = {}**

**下标 = 0**

`while 下标 < 长度(表头)`

**列名 = 表头[下标]**

`if 类型(列名) != "Text" or 列名 == ""`

`return {ok: false, code: "csv.empty_header", message: "第 " + 文本(下标 + 1) + " 列表头不能为空", column_index: 下标, headers: 表头}`

`end`
`if map.has(已见, 列名)`

`return {ok: false, code: "csv.duplicate_header", message: "表头存在重复列名: " + 列名, column: 列名, column_index: 下标, headers: 表头}`

`end`
**已见 = map.set(已见, 列名, true)**

**下标 = 下标 + 1**

`end`
`return 成功(表头)`

## 解析记录

`params(内容, 选项 = None)`

把带首行表头的 CSV 文本解析为 {headers: List<Text>, records: List<Map>}。
空输入返回空表头与空记录列表。默认严格检查行宽并拒绝重复列名，失败时保留原始行
供调用方修正；若需兼容旧版短行补空串与长行截断，可显式传入选项 {strict: false}。

**严格行宽 = true**

`if 选项 != None`

`if 类型(选项) != "Map"`

`return 失败("csv.invalid_options", "选项必须是 Map 或 None")`

`end`
`if map.has(选项, "strict")`

**严值 = map.get(选项, "strict")**

`if 类型(严值) != "Bool"`

`return 失败("csv.invalid_options", "选项 strict 必须是 Bool")`

`end`
**严格行宽 = 严值**

`end`
`end`
**已解析 = 解析(内容)**

`if not 已解析.ok`

`return 已解析`

`end`
**行表 = 已解析.value**

`if 长度(行表) == 0`

`return 成功({headers: [], records: []})`

`end`
**表头校验 = 校验表头(行表[0])**

`if not 表头校验.ok`

`return 表头校验`

`end`
**表头 = 表头校验.value**

**列数 = 长度(表头)**

**记录表 = []**

**行号 = 1**

`while 行号 < 长度(行表)`

**当前行 = 行表[行号]**

`if 严格行宽 and 长度(当前行) != 列数`

`return {ok: false, code: "csv.row_width_mismatch", message: "第 " + 文本(行号 + 1) + " 行列数与表头不一致（期望 " + 文本(列数) + "，实际 " + 文本(长度(当前行)) + "）；如需短行补空串与长行截断请显式传入 {strict: false}", row_index: 行号, expected: 列数, actual: 长度(当前行), raw_row: 当前行, headers: 表头}`

`end`
**记录 = {}**

**列号 = 0**

`while 列号 < 列数`

**值 = ""**

`if 列号 < 长度(当前行)`

**值 = 当前行[列号]**

`end`
**记录 = map.set(记录, 表头[列号], 值)**

**列号 = 列号 + 1**

`end`
**记录表 = list.append(记录表, 记录)**

**行号 = 行号 + 1**

`end`
`return 成功({headers: 表头, records: 记录表})`

## 格式化记录

`params(表头, 记录列表)`

按显式表头顺序把记录列表格式化为 CSV 文本，避免 map.keys 排序改变列顺序。
空表头且空记录列表返回空文本；缺失字段或 None 输出为空串。

`if 类型(表头) != "List"`

`return 失败("csv.invalid_header", "表头必须是文本列表")`

`end`
`if 类型(记录列表) != "List"`

`return 失败("csv.invalid_records", "记录列表必须是 List")`

`end`
`if 长度(表头) == 0`

`if 长度(记录列表) == 0`

`return 成功("")`

`end`
`return 失败("csv.empty_header", "非空记录列表需要显式表头")`

`end`
**表头校验 = 校验表头(表头)**

`if not 表头校验.ok`

`return 表头校验`

`end`
**行列表 = [表头]**

**行号 = 0**

`while 行号 < 长度(记录列表)`

**记录 = 记录列表[行号]**

`if 类型(记录) != "Map"`

`return {ok: false, code: "csv.invalid_record", message: "第 " + 文本(行号 + 1) + " 条记录必须是 Map", row_index: 行号}`

`end`
**当前行 = []**

**列号 = 0**

`while 列号 < 长度(表头)`

**列名 = 表头[列号]**

**单元格 = ""**

`if map.has(记录, 列名)`

**原值 = map.get(记录, 列名)**

`if 原值 != None`

**单元格 = 文本(原值)**

`end`
`end`
**当前行 = list.append(当前行, 单元格)**

**列号 = 列号 + 1**

`end`
**行列表 = list.append(行列表, 当前行)**

**行号 = 行号 + 1**

`end`
`return 成功(格式化(行列表))`
