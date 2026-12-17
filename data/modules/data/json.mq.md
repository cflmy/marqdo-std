
# @exec json
## 嵌套深度

`params(文本)`

按未转义字符串之外的 {/[ 计算最大嵌套深度。

**点 = text.codepoints(文本)**

**下标 = 0**

**深度 = 0**

**最大 = 0**

**字符串内 = false**

**转义 = false**

`while 下标 < 长度(点)`

**码点 = 点[下标]**

`if 字符串内`

`if 转义`

**转义 = false**

`else`
`if 码点 == 92`

**转义 = true**

`else`
`if 码点 == 34`

**字符串内 = false**

`else`
`if true`

**忽略 = 0**

`end`
`end`
`end`
`end`
`else`
`if 码点 == 34`

**字符串内 = true**

`else`
`if 码点 == 123 or 码点 == 91`

**深度 = 深度 + 1**

`if 深度 > 最大`

**最大 = 深度**

`else`
`if true`

**忽略 = 0**

`end`
`end`
`else`
`if 码点 == 125 or 码点 == 93`

`if 深度 > 0`

**深度 = 深度 - 1**

`else`
`if true`

**忽略 = 0**

`end`
`end`
`else`
`if true`

**忽略 = 0**

`end`
`end`
`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`return 最大`

## 解析

`params(文本)`

解析一个完整的 JSON 文本。值之后只允许空白；多余输入返回
json.trailing，嵌套超过 128 层返回 json.depth。成功结果只保留
{ok, value}，不暴露内部游标。

**点 = text.codepoints(文本)**

`if 嵌套深度(文本) > 128`

`return 失败("json.depth", "嵌套深度超过 128")`

`end`
**结果 = 解析值(点, 0)**

`if not 结果.ok`

`return 结果`

`end`
**位置 = 跳过空白(点, 结果.next)**

`if 位置 != 长度(点)`

`return 失败("json.trailing", "值后存在多余输入")`

`end`
`return {ok: true, value: 结果.value}`

## 成功值

`params(值, 下一位置)`

`return {ok: true, value: 值, next: 下一位置}`

## 失败

`params(代码, 消息)`

`return {ok: false, code: 代码, message: 消息}`

## 是空白

`params(码点)`

`return 码点 == 32 or 码点 == 9 or 码点 == 10 or 码点 == 13`

## 是数字

`params(码点)`

`return 码点 >= 48 and 码点 <= 57`

## 跳过空白

`params(点, 位置)`

**当前 = 位置**

`while 当前 < 长度(点) and 是空白(点[当前])`

**当前 = 当前 + 1**

`end`
`return 当前`

## 匹配

`params(点, 位置, 文本)`

**目标 = text.codepoints(文本)**

**下标 = 0**

**结果 = true**

`while 下标 < 长度(目标) and 结果`

`if 位置 + 下标 >= 长度(点)`

**结果 = false**

`else`
`if 点[位置 + 下标] != 目标[下标]`

**结果 = false**

`else`
`if true`

**继续 = 0**

`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 片段

`params(点, 起点, 终点)`

**结果 = ""**

**下标 = 起点**

`while 下标 < 终点`

**结果 = 结果 + text.from_codepoint(点[下标])**

**下标 = 下标 + 1**

`end`
`return 结果`

## 解析数字

`params(点, 位置)`

JSON 数字：可选负号、整数位、可选小数位、可选指数；含 ./e 返回 Float。

**开始 = 位置**

**当前 = 位置**

`if text.from_codepoint(点[当前]) == "-"`

**当前 = 当前 + 1**

`else`
`if true`

**非负 = 0**

`end`
`end`
**整数位 = 0**

`while 当前 < 长度(点) and 是数字(点[当前])`

**整数位 = 整数位 + 1**

**当前 = 当前 + 1**

`end`
**有小数 = false**

**小数位 = 0**

`if 当前 < 长度(点) and text.from_codepoint(点[当前]) == "."`

**有小数 = true**

**当前 = 当前 + 1**

`while 当前 < 长度(点) and 是数字(点[当前])`

**小数位 = 小数位 + 1**

**当前 = 当前 + 1**

`end`
`else`
`if true`

**忽略 = 0**

`end`
`end`
**指数位 = 0**

**指数标记 = false**

`if 当前 < 长度(点) and (text.from_codepoint(点[当前]) == "e" or text.from_codepoint(点[当前]) == "E")`

**有小数 = true**

**指数标记 = true**

**当前 = 当前 + 1**

`if 当前 < 长度(点) and (text.from_codepoint(点[当前]) == "+" or text.from_codepoint(点[当前]) == "-")`

**当前 = 当前 + 1**

`else`
`if true`

**忽略指数符号 = 0**

`end`
`end`
`while 当前 < 长度(点) and 是数字(点[当前])`

**指数位 = 指数位 + 1**

**当前 = 当前 + 1**

`end`
`else`
`if 整数位 == 0`

`return 失败("json.invalid_number", "数字缺少整数位")`

`else`
`if 有小数 and not 指数标记 and 小数位 == 0`

`return 失败("json.invalid_number", "小数缺少位数")`

`else`
`if 指数标记 and 指数位 == 0`

`return 失败("json.invalid_number", "指数缺少位数")`

`end`
`end`
`end`
`end`
**原文 = 片段(点, 开始, 当前)**

`if 有小数`

`return 成功值(小数(原文), 当前)`

`end`
`return 成功值(整数(原文), 当前)`

## 十六进制值

`params(码点)`

`if 码点 >= 48 and 码点 <= 57`

`return 码点 - 48`

`else`
`if 码点 >= 65 and 码点 <= 70`

`return 码点 - 55`

`else`
`if 码点 >= 97 and 码点 <= 102`

`return 码点 - 87`

`end`
`end`
`end`
`return 0 - 1`

## 解析字符串

`params(点, 位置)`

**当前 = 位置 + 1**

**结果 = ""**

**完成 = false**

**错误 = ""**

`while 当前 < 长度(点) and not 完成 and 错误 == ""`

**码点 = 点[当前]**

`if 码点 == 34`

**完成 = true**

**当前 = 当前 + 1**

`else`
`if 码点 == 92`

`if 当前 + 1 >= 长度(点)`

**错误 = "json.invalid_escape"**

`else`
`if true`

**转义码点 = 点[当前 + 1]**

`if 转义码点 == 34`

**结果 = 结果 + text.from_codepoint(34)**

**当前 = 当前 + 2**

`else`
`if 转义码点 == 92`

**结果 = 结果 + text.from_codepoint(92)**

**当前 = 当前 + 2**

`else`
`if 转义码点 == 47`

**结果 = 结果 + text.from_codepoint(47)**

**当前 = 当前 + 2**

`else`
`if 转义码点 == 98`

**结果 = 结果 + text.from_codepoint(8)**

**当前 = 当前 + 2**

`else`
`if 转义码点 == 102`

**结果 = 结果 + text.from_codepoint(12)**

**当前 = 当前 + 2**

`else`
`if 转义码点 == 110`

**结果 = 结果 + text.from_codepoint(10)**

**当前 = 当前 + 2**

`else`
`if 转义码点 == 114`

**结果 = 结果 + text.from_codepoint(13)**

**当前 = 当前 + 2**

`else`
`if 转义码点 == 116`

**结果 = 结果 + text.from_codepoint(9)**

**当前 = 当前 + 2**

`else`
`if 转义码点 == 117`

`if 当前 + 5 >= 长度(点)`

**错误 = "json.invalid_escape"**

`else`
`if true`

**数字 = 十六进制值(点[当前 + 2]) * 4096 + 十六进制值(点[当前 + 3]) * 256 + 十六进制值(点[当前 + 4]) * 16 + 十六进制值(点[当前 + 5])**

`if 数字 < 0 or (数字 >= 55296 and 数字 <= 57343)`

**错误 = "json.invalid_escape"**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(数字)**

**当前 = 当前 + 6**

`end`
`end`
`end`
`end`
`else`
`if true`

**错误 = "json.invalid_escape"**

`end`
`end`
`end`
`end`
`end`
`end`
`end`
`end`
`end`
`end`
`end`
`end`
`else`
`if true`

**结果 = 结果 + text.from_codepoint(码点)**

**当前 = 当前 + 1**

`end`
`end`
`end`
`end`
`if 错误 != ""`

`return 失败("json.invalid_string", "字符串转义无效")`

`else`
`if not 完成`

`return 失败("json.unexpected_eof", "字符串未闭合")`

`end`
`end`
`return 成功值(结果, 当前)`

## 解析对象

`params(点, 位置)`

`return 解析对象项(点, 位置 + 1, {})`

## 解析对象项

`params(点, 位置, 已解析)`

**位置 = 跳过空白(点, 位置)**

`if 位置 >= 长度(点)`

`return 失败("json.unexpected_eof", "对象未闭合")`

`end`
**当前 = text.from_codepoint(点[位置])**

`if 当前 == "}"`

`return 成功值(已解析, 位置 + 1)`

`end`
**键结果 = 解析字符串(点, 位置)**

`if not 键结果.ok`

`return 键结果`

`end`
**键 = 键结果.value**

**位置 = 跳过空白(点, 键结果.next)**

`if 位置 >= 长度(点)`

`return 失败("json.unexpected_eof", "对象缺少冒号")`

`else`
`if text.from_codepoint(点[位置]) != ":"`

`return 失败("json.invalid_object", "对象缺少冒号")`

`end`
`end`
**位置 = 跳过空白(点, 位置 + 1)**

**值结果 = 解析值(点, 位置)**

`if not 值结果.ok`

`return 值结果`

`end`
**新的已解析 = map.set(已解析, 键, 值结果.value)**

**位置 = 跳过空白(点, 值结果.next)**

`if 位置 >= 长度(点)`

`return 失败("json.unexpected_eof", "对象未闭合")`

`end`
**分隔 = text.from_codepoint(点[位置])**

`if 分隔 == ","`

`return 解析对象项(点, 位置 + 1, 新的已解析)`

`else`
`if 分隔 == "}"`

`return 成功值(新的已解析, 位置 + 1)`

`else`
`if true`

`return 失败("json.invalid_object", "对象缺少逗号或 }")`

`end`
`end`
`end`
## 解析值

`params(点, 位置)`

**位置 = 跳过空白(点, 位置)**

`if 位置 >= 长度(点)`

`return 失败("json.unexpected_eof", "需要值")`

`end`
**首 = text.from_codepoint(点[位置])**

**首码点 = 点[位置]**

`if 首码点 == 34`

`return 解析字符串(点, 位置)`

`else`
`if 首码点 == 123`

`return 解析对象(点, 位置)`

`else`
`if 首 == "["`

`return 解析数组(点, 位置)`

`else`
`if 首 == "-" or 是数字(点[位置])`

`return 解析数字(点, 位置)`

`else`
`if 首 == "t"`

`if 匹配(点, 位置, "true")`

`return 成功值(true, 位置 + 4)`

`else`
`if true`

`return 失败("json.invalid_literal", "无效字面量")`

`end`
`end`
`else`
`if 首 == "f"`

`if 匹配(点, 位置, "false")`

`return 成功值(false, 位置 + 5)`

`else`
`if true`

`return 失败("json.invalid_literal", "无效字面量")`

`end`
`end`
`else`
`if 首 == "n"`

`if 匹配(点, 位置, "null")`

`return 成功值(None, 位置 + 4)`

`else`
`if true`

`return 失败("json.invalid_literal", "无效字面量")`

`end`
`end`
`else`
`if true`

`return 失败("json.unexpected_token", "不支持的值")`

`end`
`end`
`end`
`end`
`end`
`end`
`end`
`end`
## 解析数组

`params(点, 位置)`

`return 解析数组项(点, 位置 + 1, [])`

## 解析数组项

`params(点, 位置, 已解析)`

**位置 = 跳过空白(点, 位置)**

`if 位置 >= 长度(点)`

`return 失败("json.unexpected_eof", "数组未闭合")`

`end`
**当前 = text.from_codepoint(点[位置])**

`if 当前 == "]"`

`return 成功值(已解析, 位置 + 1)`

`end`
**项 = 解析值(点, 位置)**

`if not 项.ok`

`return 项`

`end`
**新的已解析 = list.append(已解析, 项.value)**

**位置 = 跳过空白(点, 项.next)**

`if 位置 >= 长度(点)`

`return 失败("json.unexpected_eof", "数组未闭合")`

`end`
**分隔 = text.from_codepoint(点[位置])**

`if 分隔 == ","`

`return 解析数组项(点, 位置 + 1, 新的已解析)`

`else`
`if 分隔 == "]"`

`return 成功值(新的已解析, 位置 + 1)`

`else`
`if true`

`return 失败("json.invalid_array", "数组缺少逗号或 ]")`

`end`
`end`
`end`
## 格式化文本

`params(文本)`

**点 = text.codepoints(文本)**

**`结果 = "\""`**

**下标 = 0**

`while 下标 < 长度(点)`

**码点 = 点[下标]**

`if 码点 == 34`

**`结果 = 结果 + "\\\""`**

`else`
`if 码点 == 92`

**`结果 = 结果 + "\\\\"`**

`else`
`if 码点 == 10`

**`结果 = 结果 + "\\n"`**

`else`
`if 码点 == 9`

**`结果 = 结果 + "\\t"`**

`else`
`if 码点 == 13`

**`结果 = 结果 + "\\r"`**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(码点)**

`end`
`end`
`end`
`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
``return 结果 + "\""``

## 格式化列表

`params(列表)`

**结果 = "["**

**下标 = 0**

`while 下标 < 长度(列表)`

`if 下标 > 0`

**结果 = 结果 + ", "**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**结果 = 结果 + 格式化(列表[下标])**

**下标 = 下标 + 1**

`end`
`return 结果 + "]"`

## 格式化对象

`params(映射)`

**键列表 = map.keys(映射)**

**结果 = "{"**

**下标 = 0**

`while 下标 < 长度(键列表)`

`if 下标 > 0`

**结果 = 结果 + ", "**

`else`
`if true`

**忽略 = 0**

`end`
`end`
**当前键 = 键列表[下标]**

**结果 = 结果 + 格式化文本(当前键) + ": " + 格式化(map.get(映射, 当前键))**

**下标 = 下标 + 1**

`end`
`return 结果 + "}"`

## 格式化

`params(值)`

**类别 = 类型(值)**

`if 类别 == "Text"`

`return 格式化文本(值)`

`else`
`if 类别 == "None"`

`return "null"`

`else`
`if 类别 == "Bool" or 类别 == "Int" or 类别 == "Float"`

`return 文本(值)`

`else`
`if 类别 == "List"`

`return 格式化列表(值)`

`else`
`if 类别 == "Map"`

`return 格式化对象(值)`

`end`
`end`
`end`
`end`
`end`
`return "null"`

## 解析多个

`params(文本)`

解析连续多个 JSON 值（空白分隔），返回 {ok:true, value:List}。
任一项失败时返回该项的错误，不返回部分结果。

**点 = text.codepoints(文本)**

**位置 = 跳过空白(点, 0)**

**结果 = []**

`while 位置 < 长度(点)`

**项 = 解析值(点, 位置)**

`if not 项.ok`

`return 项`

`end`
**结果 = list.append(结果, 项.value)**

**位置 = 跳过空白(点, 项.next)**

`end`
`return {ok: true, value: 结果}`

## 校验安全整数

`params(值)`

递归检查 JSON 值中的所有整数是否落在 IEEE 754 安全整数范围 [-9007199254740991, 9007199254740991] 内；
超界返回可恢复错误 json.unsafe_integer。

**类别 = 类型(值)**

`if 类别 == "Int"`

`if 值 < -9007199254740991 or 值 > 9007199254740991`

`return 失败("json.unsafe_integer", "整数超出 IEEE 754 安全整数范围 [-9007199254740991, 9007199254740991]")`

`end`
`return {ok: true, value: 值}`

`end`
`if 类别 == "List"`

**下标 = 0**

`while 下标 < 长度(值)`

**项 = 校验安全整数(值[下标])**

`if not 项.ok`

`return 项`

`end`
**下标 = 下标 + 1**

`end`
`return {ok: true, value: 值}`

`end`
`if 类别 == "Map"`

**键表 = map.keys(值)**

**下标 = 0**

`while 下标 < 长度(键表)`

**项 = 校验安全整数(map.get(值, 键表[下标]))**

`if not 项.ok`

`return 项`

`end`
**下标 = 下标 + 1**

`end`
`return {ok: true, value: 值}`

`end`
`return {ok: true, value: 值}`

## 严格解析

`params(内容, 选项 = None)`

在普通解析之外显式选择严格语义：拒绝同一对象层内的重复键（按解码后
键比较）与无法表示为有限值的数字；传入可选 {safe_int: true} 时额外拒绝
超出 IEEE 754 安全整数范围的整数（json.unsafe_integer）；普通 json.解析 的公开行为不变。

**检查安全整数 = false**

`if 选项 != None`

`if 类型(选项) != "Map"`

`return 失败("json.invalid_options", "选项必须是 Map 或 None")`

`end`
`if map.has(选项, "safe_int")`

**严整 = map.get(选项, "safe_int")**

`if 类型(严整) != "Bool"`

`return 失败("json.invalid_options", "选项 safe_int 必须是 Bool")`

`end`
**检查安全整数 = 严整**

`end`
`end`
**点 = text.codepoints(内容)**

`if 嵌套深度(内容) > 128`
`return 失败("json.depth", "嵌套深度超过 128")`
`end`

**检查 = 严格检查值(点, 0)**

`if not 检查.ok`
`return 检查`
`end`

**位置 = 跳过空白(点, 检查.next)**

`if 位置 != 长度(点)`
`return 失败("json.trailing", "值后存在多余输入")`
`end`

**已解析 = 解析(内容)**

`if not 已解析.ok`

`return 已解析`

`end`
`if 检查安全整数`

**安全 = 校验安全整数(已解析.value)**

`if not 安全.ok`

`return 安全`

`end`
`end`
`return 已解析`

## 严格检查值

`params(点, 位置)`

**位置 = 跳过空白(点, 位置)**

`if 位置 >= 长度(点)`
`return 失败("json.unexpected_eof", "需要值")`
`end`

**码点 = 点[位置]**

`if 码点 == 123`
`return 严格检查对象(点, 位置 + 1)`
`else`
`if 码点 == 91`
`return 严格检查数组(点, 位置 + 1)`
`else`
`if 码点 == 34`
**文本结果 = 解析字符串(点, 位置)**
`if not 文本结果.ok`
`return 文本结果`
`end`
`return 成功值(None, 文本结果.next)`
`else`
`if 码点 == 45 or 是数字(码点)`
**开始 = 位置**
**数字结果 = 解析数字(点, 位置)**
`if not 数字结果.ok`
`return 数字结果`
`end`
**原文 = 片段(点, 开始, 数字结果.next)**
`if not 有限数字文本(原文)`
`return 失败("json.non_finite_number", "数字无法表示为有限值")`
`end`
`return 成功值(None, 数字结果.next)`
`else`
`return 解析值(点, 位置)`
`end`
`end`
`end`
`end`

## 严格检查对象

`params(点, 位置)`
`return 严格检查对象项(点, 位置, {})`

## 严格检查对象项

`params(点, 位置, 已见)`

**位置 = 跳过空白(点, 位置)**

`if 位置 >= 长度(点)`
`return 失败("json.unexpected_eof", "对象未闭合")`
`end`

**当前 = text.from_codepoint(点[位置])**

`if 当前 == "}"`
`return 成功值(None, 位置 + 1)`
`end`

**键结果 = 解析字符串(点, 位置)**

`if not 键结果.ok`
`return 键结果`
`end`

**键 = 键结果.value**

`if map.has(已见, 键)`
`return 失败("json.duplicate_key", "同一对象层内存在重复键")`
`end`

**更新的已见 = map.set(已见, 键, true)**

**位置 = 跳过空白(点, 键结果.next)**

`if 位置 >= 长度(点)`
`return 失败("json.unexpected_eof", "对象缺少冒号")`
`else`
`if text.from_codepoint(点[位置]) != ":"`
`return 失败("json.invalid_object", "对象缺少冒号")`
`end`
`end`

**值检查 = 严格检查值(点, 位置 + 1)**

`if not 值检查.ok`
`return 值检查`
`end`

**位置 = 跳过空白(点, 值检查.next)**

`if 位置 >= 长度(点)`
`return 失败("json.unexpected_eof", "对象未闭合")`
`end`

**分隔 = text.from_codepoint(点[位置])**

`if 分隔 == ","`
`return 严格检查对象项(点, 位置 + 1, 更新的已见)`
`else`
`if 分隔 == "}"`
`return 成功值(None, 位置 + 1)`
`else`
`return 失败("json.invalid_object", "对象缺少逗号或 }")`
`end`
`end`

## 严格检查数组

`params(点, 位置)`
`return 严格检查数组项(点, 位置)`

## 严格检查数组项

`params(点, 位置)`

**位置 = 跳过空白(点, 位置)**

`if 位置 >= 长度(点)`
`return 失败("json.unexpected_eof", "数组未闭合")`
`end`

**当前 = text.from_codepoint(点[位置])**

`if 当前 == "]"`
`return 成功值(None, 位置 + 1)`
`end`

**项检查 = 严格检查值(点, 位置)**

`if not 项检查.ok`
`return 项检查`
`end`

**位置 = 跳过空白(点, 项检查.next)**

`if 位置 >= 长度(点)`
`return 失败("json.unexpected_eof", "数组未闭合")`
`end`

**分隔 = text.from_codepoint(点[位置])**

`if 分隔 == ","`
`return 严格检查数组项(点, 位置 + 1)`
`else`
`if 分隔 == "]"`
`return 成功值(None, 位置 + 1)`
`else`
`return 失败("json.invalid_array", "数组缺少逗号或 ]")`
`end`
`end`

## 有限数字文本

`params(原文)`

判断 JSON 数字原文是否可用 binary64 有限值表示：十进制量级超过 308
即溢出；量级正好 308 时与 binary64 最大值 1.7976931348623157e308 的
显著数字比较。下溢为 0 仍属有限值。

**点 = text.codepoints(原文)**

**下标 = 0**

`if 下标 < 长度(点) and 点[下标] == 45`
**下标 = 下标 + 1**
`else`
`if true`
**忽略符号 = 0**
`end`
`end`

**整数起 = 下标**

`while 下标 < 长度(点) and 是数字(点[下标])`
**下标 = 下标 + 1**
`end`

**整数终 = 下标**

**小数起 = 下标**

`if 下标 < 长度(点) and 点[下标] == 46`
**下标 = 下标 + 1**
**小数起 = 下标**
`while 下标 < 长度(点) and 是数字(点[下标])`
**下标 = 下标 + 1**
`end`
`else`
`if true`
**忽略小数 = 0**
`end`
`end`

**小数终 = 下标**

**指数 = 0**

`if 下标 < 长度(点) and (点[下标] == 101 or 点[下标] == 69)`
**下标 = 下标 + 1**
**指数负 = false**
`if 下标 < 长度(点) and 点[下标] == 43`
**下标 = 下标 + 1**
`else`
`if 下标 < 长度(点) and 点[下标] == 45`
**指数负 = true**
**下标 = 下标 + 1**
`else`
`if true`
**忽略指数符号 = 0**
`end`
`end`
`end`
`while 下标 < 长度(点) and 是数字(点[下标])`
`if 指数 < 100000`
**指数 = 指数 * 10 + (点[下标] - 48)**
`else`
`if true`
**指数 = 100000**
`end`
`end`
**下标 = 下标 + 1**
`end`
`if 指数负`
**指数 = 0 - 指数**
`end`
`else`
`if true`
**忽略指数 = 0**
`end`
`end`

**有效 = 严格有效数字(点, 整数起, 整数终, 小数起, 小数终)**

`if 长度(有效) == 0`
`return true`
`end`

**量级 = 0**

`if 有效首位整数(点, 整数起, 整数终)`
**量级 = (整数终 - 有效起点(点, 整数起, 整数终)) - 1 + 指数**
`else`
**量级 = (0 - (有效起点(点, 小数起, 小数终) - 小数起 + 1)) + 指数**
`end`

`if 量级 > 308`
`return false`
`end`

`if 量级 < 308`
`return true`
`end`

`return 有效数字不超过上限(有效)`

## 有效首位整数

`params(点, 起点, 终点)`

**下标 = 起点**

`while 下标 < 终点`
`if 点[下标] != 48`
`return true`
`end`
**下标 = 下标 + 1**
`end`
`return false`

## 有效起点

`params(点, 起点, 终点)`

**下标 = 起点**

`while 下标 < 终点`
`if 点[下标] != 48`
`return 下标`
`end`
**下标 = 下标 + 1**
`end`
`return 终点`

## 严格有效数字

`params(点, 整数起, 整数终, 小数起, 小数终)`

**有效 = []**

**开始 = false**

**下标 = 整数起**

`while 下标 < 整数终`
`if 开始 or 点[下标] != 48`
**开始 = true**
`if 长度(有效) < 17`
**有效 = list.append(有效, 点[下标] - 48)**
`else`
`if true`
**忽略多余 = 0**
`end`
`end`
`end`
**下标 = 下标 + 1**
`end`

**下标 = 小数起**

`while 下标 < 小数终`
`if 开始 or 点[下标] != 48`
**开始 = true**
`if 长度(有效) < 17`
**有效 = list.append(有效, 点[下标] - 48)**
`else`
`if true`
**忽略多余 = 0**
`end`
`end`
`end`
**下标 = 下标 + 1**
`end`

`return 有效`

## 有效数字不超过上限

`params(有效)`

**上限 = text.codepoints("17976931348623157")**

**下标 = 0**

`while 下标 < 17`
**数字 = 0**
`if 下标 < 长度(有效)`
**数字 = 有效[下标]**
`end`
**限制 = 上限[下标] - 48**
`if 数字 > 限制`
`return false`
`end`
`if 数字 < 限制`
`return true`
`end`
**下标 = 下标 + 1**
`end`

`return true`
