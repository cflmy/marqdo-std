
# @exec cli

## 片段文本

`params(点, 起点, 终点)`

**结果 = ""**

**下标 = 起点**

`while 下标 < 终点`

**结果 = 结果 + text.from_codepoint(点[下标])**

**下标 = 下标 + 1**

`end`
`return 结果`

## 查找等号

`params(点, 起点)`

**下标 = 起点**

`while 下标 < 长度(点)`

`if 点[下标] == 61`

`return 下标`

`end`
**下标 = 下标 + 1**

`end`
`return -1`

## 选项值开始

`params(参数列表, 下一位置)`

`if 下一位置 >= 长度(参数列表)`

`return false`

`end`
**下一点 = text.codepoints(参数列表[下一位置])**

`if 长度(下一点) == 0`

`return true`

`end`
`return 下一点[0] != 45`

## 解析布尔标志集

`params(选项)`

**集合 = {}**

`if 选项 == None`

`return {ok: true, value: 集合}`

`end`
`if 类型(选项) != "Map"`

`return {ok: false, code: "cli.invalid_options", message: "选项必须是 Map 或 None"}`

`end`
`if not map.has(选项, "flags")`

`return {ok: true, value: 集合}`

`end`
**标志列表 = map.get(选项, "flags")**

`if 类型(标志列表) != "List"`

`return {ok: false, code: "cli.invalid_options", message: "选项 flags 必须是文本列表"}`

`end`
**下标 = 0**

`while 下标 < 长度(标志列表)`

**名 = 标志列表[下标]**

`if 类型(名) != "Text" or 名 == ""`

`return {ok: false, code: "cli.invalid_options", message: "选项 flags 中的标志名必须是非空文本", index: 下标}`

`end`
**集合 = map.set(集合, 名, true)**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: 集合}`

## 解析

`params(参数列表, 选项 = None)`

纯函数解析显式传入的应用参数列表（不隐式读取宿主 argv），支持 --键 值、--键=值、
--开关、-短选项、-abc 组合开关以及 -- 结束选项解析。位置参数统一保存在键 _ 下的列表。
可通过可选 选项 {flags: ["verbose"]} 声明纯布尔标志，避免吞掉紧随其后的位置参数。

`if 类型(参数列表) != "List"`

`return {ok: false, code: "cli.invalid_args", message: "参数列表必须是文本列表（3.x 不隐式读取宿主 argv，请显式传入参数列表）"}`

`end`
**标志结果 = 解析布尔标志集(选项)**

`if not 标志结果.ok`

`return 标志结果`

`end`
**布尔集 = 标志结果.value**

**校验位 = 0**

`while 校验位 < 长度(参数列表)`

`if 类型(参数列表[校验位]) != "Text"`

`return {ok: false, code: "cli.invalid_args", message: "第 " + 文本(校验位) + " 项参数必须是文本", index: 校验位}`

`end`
**校验位 = 校验位 + 1**

`end`
**结果 = {}**

**位置参数 = []**

**下标 = 0**

**已终止选项 = false**

`while 下标 < 长度(参数列表)`

**当前 = 参数列表[下标]**

`if 已终止选项`

**位置参数 = list.append(位置参数, 当前)**

**下标 = 下标 + 1**

`else`
`if true`

**点 = text.codepoints(当前)**

`if 长度(点) >= 2 and 点[0] == 45 and 点[1] == 45`

`if 长度(点) == 2`

**已终止选项 = true**

**下标 = 下标 + 1**

`else`
`if true`

**等号 = 查找等号(点, 2)**

`if 等号 >= 0`

**键 = 片段文本(点, 2, 等号)**

`if 键 == ""`

`return {ok: false, code: "cli.empty_option_name", message: "长选项名不能为空", index: 下标}`

`end`
**值 = 片段文本(点, 等号 + 1, 长度(点))**

**结果 = map.set(结果, 键, 值)**

**下标 = 下标 + 1**

`else`
`if true`

**键 = 片段文本(点, 2, 长度(点))**

`if map.has(布尔集, 键)`

**结果 = map.set(结果, 键, true)**

**下标 = 下标 + 1**

`else`
`if 选项值开始(参数列表, 下标 + 1)`

**结果 = map.set(结果, 键, 参数列表[下标 + 1])**

**下标 = 下标 + 2**

`else`
`if true`

**结果 = map.set(结果, 键, true)**

**下标 = 下标 + 1**

`end`
`end`
`end`
`end`
`end`
`end`
`end`
`else`
`if 长度(点) >= 2 and 点[0] == 45`

`if 长度(点) == 2`

**短键 = 片段文本(点, 1, 2)**

`if map.has(布尔集, 短键)`

**结果 = map.set(结果, 短键, true)**

**下标 = 下标 + 1**

`else`
`if 选项值开始(参数列表, 下标 + 1)`

**结果 = map.set(结果, 短键, 参数列表[下标 + 1])**

**下标 = 下标 + 2**

`else`
`if true`

**结果 = map.set(结果, 短键, true)**

**下标 = 下标 + 1**

`end`
`end`
`end`
`else`
`if true`

**字符位 = 1**

`while 字符位 < 长度(点)`

**结果 = map.set(结果, text.from_codepoint(点[字符位]), true)**

**字符位 = 字符位 + 1**

`end`
**下标 = 下标 + 1**

`end`
`end`
`else`
`if true`

**位置参数 = list.append(位置参数, 当前)**

**下标 = 下标 + 1**

`end`
`end`
`end`
`end`
`end`
`end`
**结果 = map.set(结果, "_", 位置参数)**

`return {ok: true, value: 结果}`
