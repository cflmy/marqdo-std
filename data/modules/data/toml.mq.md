
# @exec toml

## 成功

`params(值)`

`return {ok: true, value: 值}`

## 失败

`params(代码, 消息)`

`return {ok: false, code: 代码, message: 消息}`

## 片段文本

`params(点, 起, 止)`

**结果 = ""**

**下标 = 起**

`while 下标 < 止`

**结果 = 结果 + text.from_codepoint(点[下标])**

**下标 = 下标 + 1**

`end`
`return 结果`

## 是空白

`params(码)`

`return 码 == 32 or 码 == 9`

## 是数字

`params(码)`

`return 码 >= 48 and 码 <= 57`

## 是裸键字符

`params(码)`

`return (码 >= 65 and 码 <= 90) or (码 >= 97 and 码 <= 122) or (码 >= 48 and 码 <= 57) or 码 == 95 or 码 == 45`

## 跳过水平空白

`params(点, 位置)`

`while 位置 < 长度(点) and 是空白(点[位置])`

**位置 = 位置 + 1**

`end`
`return 位置`

## 跳过空白与注释

`params(点, 位置)`

**继续 = true**

`while 继续 and 位置 < 长度(点)`

**码 = 点[位置]**

`if 码 == 32 or 码 == 9 or 码 == 10 or 码 == 13`

**位置 = 位置 + 1**

`else`
`if 码 == 35`

`while 位置 < 长度(点) and 点[位置] != 10`

**位置 = 位置 + 1**

`end`
`else`
`if true`

**继续 = false**

`end`
`end`
`end`
`end`
`return 位置`

## 跳过行尾

`params(点, 位置)`

**位置 = 跳过水平空白(点, 位置)**

`if 位置 >= 长度(点)`

`return 成功(位置)`

`end`
`if 点[位置] == 35`

`while 位置 < 长度(点) and 点[位置] != 10`

**位置 = 位置 + 1**

`end`
`end`
`if 位置 >= 长度(点)`

`return 成功(位置)`

`end`
`if 点[位置] == 13`

**位置 = 位置 + 1**

`end`
`if 位置 < 长度(点) and 点[位置] == 10`

`return 成功(位置 + 1)`

`end`
`return 失败("toml.invalid_syntax", "行尾存在未预期字符")`

## 解析双引号串

`params(点, 位置)`

**下标 = 位置 + 1**

**结果 = ""**

**完成 = false**

`while 下标 < 长度(点) and not 完成`

**码 = 点[下标]**

`if 码 == 34`

**完成 = true**

**下标 = 下标 + 1**

`else`
`if 码 == 10 or 码 == 13`

`return 失败("toml.invalid_syntax", "单行双引号字符串不能包含未转义换行")`

`else`
`if 码 == 92`

`if 下标 + 1 >= 长度(点)`

`return 失败("toml.invalid_syntax", "字符串转义不完整")`

`end`
**转义 = 点[下标 + 1]**

`if 转义 == 34`

**`结果 = 结果 + "\""`**

`else`
`if 转义 == 92`

**`结果 = 结果 + "\\"`**

`else`
`if 转义 == 110`

**结果 = 结果 + "\n"**

`else`
`if 转义 == 116`

**结果 = 结果 + "\t"**

`else`
`if 转义 == 114`

**结果 = 结果 + "\r"**

`else`
`if 转义 == 98`

**结果 = 结果 + text.from_codepoint(8)**

`else`
`if 转义 == 102`

**结果 = 结果 + text.from_codepoint(12)**

`else`
`if true`

`return 失败("toml.invalid_syntax", "不支持的字符串转义")`

`end`
`end`
`end`
`end`
`end`
`end`
`end`
`end`
**下标 = 下标 + 2**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(码)**

**下标 = 下标 + 1**

`end`
`end`
`end`
`end`
`end`
`if not 完成`

`return 失败("toml.invalid_syntax", "双引号字符串未闭合")`

`end`
`return {ok: true, value: 结果, next: 下标}`

## 解析单引号串

`params(点, 位置)`

**下标 = 位置 + 1**

**结果 = ""**

**完成 = false**

`while 下标 < 长度(点) and not 完成`

**码 = 点[下标]**

`if 码 == 39`

**完成 = true**

**下标 = 下标 + 1**

`else`
`if 码 == 10 or 码 == 13`

`return 失败("toml.invalid_syntax", "单行字面字符串不能包含换行")`

`else`
`if true`

**结果 = 结果 + text.from_codepoint(码)**

**下标 = 下标 + 1**

`end`
`end`
`end`
`end`
`if not 完成`

`return 失败("toml.invalid_syntax", "单引号字符串未闭合")`

`end`
`return {ok: true, value: 结果, next: 下标}`

## 解析键段

`params(点, 位置)`

**位置 = 跳过水平空白(点, 位置)**

`if 位置 >= 长度(点)`

`return 失败("toml.invalid_syntax", "缺少键名")`

`end`
`if 点[位置] == 34`

`return 解析双引号串(点, 位置)`

`end`
`if 点[位置] == 39`

`return 解析单引号串(点, 位置)`

`end`
**起 = 位置**

`while 位置 < 长度(点) and 是裸键字符(点[位置])`

**位置 = 位置 + 1**

`end`
`if 位置 == 起`

`return 失败("toml.invalid_syntax", "键名包含非法字符")`

`end`
`return {ok: true, value: 片段文本(点, 起, 位置), next: 位置}`

## 解析键路径

`params(点, 位置)`

**首段 = 解析键段(点, 位置)**

`if not 首段.ok`

`return 首段`

`end`
**路径 = [首段.value]**

**当前 = 跳过水平空白(点, 首段.next)**

`while 当前 < 长度(点) and 点[当前] == 46`

**下一段 = 解析键段(点, 当前 + 1)**

`if not 下一段.ok`

`return 下一段`

`end`
**路径 = list.append(路径, 下一段.value)**

**当前 = 跳过水平空白(点, 下一段.next)**

`end`
`return {ok: true, value: 路径, next: 当前}`

## 是值分隔符

`params(码)`

`return 码 == 32 or 码 == 9 or 码 == 10 or 码 == 13 or 码 == 35 or 码 == 44 or 码 == 93 or 码 == 125`

## 解析多位数字

`params(点, 起点, 位数)`

`if 起点 + 位数 > 长度(点)`

`return -1`

`end`
**值 = 0**

**偏移 = 0**

`while 偏移 < 位数`

**码 = 点[起点 + 偏移]**

`if not 是数字(码)`

`return -1`

`end`
**值 = 值 * 10 + (码 - 48)**

**偏移 = 偏移 + 1**

`end`
`return 值`

## 校验日期时间文本

`params(原文)`

校验 TOML ISO 日期（YYYY-MM-DD）、时间（HH:MM:SS）或日期时间（YYYY-MM-DD[T| ]HH:MM:SS[.fff][Z|±HH:MM]）。

**点 = text.codepoints(原文)**

**长 = 长度(点)**

`if 长 == 10 and 点[4] == 45 and 点[7] == 45`

**年 = 解析多位数字(点, 0, 4)**

**月 = 解析多位数字(点, 5, 2)**

**日 = 解析多位数字(点, 8, 2)**

`return 年 >= 0 and 月 >= 1 and 月 <= 12 and 日 >= 1 and 日 <= 31`

`end`
`if 长 >= 8 and 点[2] == 58 and 点[5] == 58`

**时 = 解析多位数字(点, 0, 2)**

**分 = 解析多位数字(点, 3, 2)**

**秒 = 解析多位数字(点, 6, 2)**

`return 时 >= 0 and 时 <= 23 and 分 >= 0 and 分 <= 59 and 秒 >= 0 and 秒 <= 60`

`end`
`if 长 >= 19 and 点[4] == 45 and 点[7] == 45 and (点[10] == 84 or 点[10] == 116 or 点[10] == 32) and 点[13] == 58 and 点[16] == 58`

**年 = 解析多位数字(点, 0, 4)**

**月 = 解析多位数字(点, 5, 2)**

**日 = 解析多位数字(点, 8, 2)**

**时 = 解析多位数字(点, 11, 2)**

**分 = 解析多位数字(点, 14, 2)**

**秒 = 解析多位数字(点, 17, 2)**

`if not (年 >= 0 and 月 >= 1 and 月 <= 12 and 日 >= 1 and 日 <= 31 and 时 >= 0 and 时 <= 23 and 分 >= 0 and 分 <= 59 and 秒 >= 0 and 秒 <= 60)`

`return false`

`end`
**位 = 19**

`if 位 < 长 and 点[位] == 46`

**位 = 位 + 1**

**有小数 = false**

`while 位 < 长 and 是数字(点[位])`

**位 = 位 + 1**

**有小数 = true**

`end`
`if not 有小数`

`return false`

`end`
`end`
`if 位 == 长`

`return true`

`end`
`if 位 + 1 == 长 and (点[位] == 90 or 点[位] == 122)`

`return true`

`end`
`if 位 + 6 == 长 and (点[位] == 43 or 点[位] == 45) and 点[位 + 3] == 58`

**偏时 = 解析多位数字(点, 位 + 1, 2)**

**偏分 = 解析多位数字(点, 位 + 4, 2)**

`return 偏时 >= 0 and 偏时 <= 23 and 偏分 >= 0 and 偏分 <= 59`

`end`
`end`
`return false`

## 去掉下划线校验数字

`params(原文)`

**点 = text.codepoints(原文)**

**长 = 长度(点)**

`if 长 == 0`

`return 失败("toml.invalid_syntax", "空数字")`

`end`
**清理 = ""**

**下标 = 0**

**有小数或指数 = false**

`while 下标 < 长`

**码 = 点[下标]**

`if 码 == 95`

`if 下标 == 0 or 下标 + 1 >= 长 or not 是数字(点[下标 - 1]) or not 是数字(点[下标 + 1])`

`return 失败("toml.invalid_syntax", "数字下划线位置非法")`

`end`
`else`
`if true`

`if 码 == 46 or 码 == 101 or 码 == 69`

**有小数或指数 = true**

`end`
**清理 = 清理 + text.from_codepoint(码)**

`end`
`end`
**下标 = 下标 + 1**

`end`
`return {ok: true, text: 清理, is_float: 有小数或指数}`

## 解析标量

`params(点, 位置)`

**起 = 位置**

`while 位置 < 长度(点) and not 是值分隔符(点[位置])`

**位置 = 位置 + 1**

`end`
**原文 = 片段文本(点, 起, 位置)**

`if 原文 == ""`

`return 失败("toml.invalid_syntax", "缺少值")`

`end`
`if 原文 == "true"`

`return {ok: true, value: true, next: 位置}`

`end`
`if 原文 == "false"`

`return {ok: true, value: false, next: 位置}`

`end`
`if 原文 == "inf" or 原文 == "+inf" or 原文 == "-inf" or 原文 == "nan" or 原文 == "+nan" or 原文 == "-nan"`

`return 失败("toml.non_finite_number", "不支持非有限浮点值: " + 原文)`

`end`
`if 校验日期时间文本(原文)`

`return {ok: true, value: 原文, next: 位置}`

`end`
**清理 = 去掉下划线校验数字(原文)**

`if not 清理.ok`

`return 清理`

`end`
**纯文 = 清理.text**

**纯点 = text.codepoints(纯文)**

**检验位 = 0**

`if 长度(纯点) > 0 and (纯点[0] == 43 or 纯点[0] == 45)`

**检验位 = 1**

`end`
`if 检验位 >= 长度(纯点) or not 是数字(纯点[检验位])`

`return 失败("toml.invalid_syntax", "无法识别的标量值: " + 原文)`

`end`
`if not 清理.is_float`

**扫 = 检验位**

`while 扫 < 长度(纯点)`

`if not 是数字(纯点[扫])`

`return 失败("toml.invalid_syntax", "非法整数: " + 原文)`

`end`
**扫 = 扫 + 1**

`end`
**去加 = 纯文**

`if 长度(纯点) > 0 and 纯点[0] == 43`

**去加 = 片段文本(纯点, 1, 长度(纯点))**

`end`
`return {ok: true, value: 整数(去加), next: 位置}`

`end`
**扫 = 检验位**

**见点 = false**

**见指 = false**

`while 扫 < 长度(纯点)`

**码 = 纯点[扫]**

`if 是数字(码)`

**扫 = 扫 + 1**

`else`
`if 码 == 46 and not 见点 and not 见指`

**见点 = true**

`if 扫 + 1 >= 长度(纯点) or not 是数字(纯点[扫 + 1])`

`return 失败("toml.invalid_syntax", "非法浮点数: " + 原文)`

`end`
**扫 = 扫 + 1**

`else`
`if (码 == 101 or 码 == 69) and not 见指`

**见指 = true**

**扫 = 扫 + 1**

`if 扫 < 长度(纯点) and (纯点[扫] == 43 or 纯点[扫] == 45)`

**扫 = 扫 + 1**

`end`
`if 扫 >= 长度(纯点) or not 是数字(纯点[扫])`

`return 失败("toml.invalid_syntax", "非法浮点指数: " + 原文)`

`end`
`else`
`if true`

`return 失败("toml.invalid_syntax", "非法浮点数: " + 原文)`

`end`
`end`
`end`
`end`
`end`
`return {ok: true, value: 小数(纯文), next: 位置}`

## 解析数组

`params(点, 位置)`

**当前 = 跳过空白与注释(点, 位置 + 1)**

**项表 = []**

`if 当前 < 长度(点) and 点[当前] == 93`

`return {ok: true, value: 项表, next: 当前 + 1}`

`end`
**继续 = true**

`while 继续`

**值结果 = 解析值(点, 当前)**

`if not 值结果.ok`

`return 值结果`

`end`
**项表 = list.append(项表, 值结果.value)**

**当前 = 跳过空白与注释(点, 值结果.next)**

`if 当前 >= 长度(点)`

`return 失败("toml.invalid_syntax", "数组未闭合")`

`end`
`if 点[当前] == 93`

**当前 = 当前 + 1**

**继续 = false**

`else`
`if 点[当前] == 44`

**当前 = 跳过空白与注释(点, 当前 + 1)**

`if 当前 < 长度(点) and 点[当前] == 93`

**当前 = 当前 + 1**

**继续 = false**

`end`
`else`
`if true`

`return 失败("toml.invalid_syntax", "数组元素间缺少逗号或右括号")`

`end`
`end`
`end`
`end`
`return {ok: true, value: 项表, next: 当前}`

## 写入路径

`params(表, 路径, 下标, 值)`

按点分路径把 值 写入嵌套 Map；禁止覆盖已有键或穿透非 Map 值。

**键 = 路径[下标]**

`if 下标 + 1 == 长度(路径)`

`if map.has(表, 键)`

`return 失败("toml.duplicate_key", "重复定义键: " + 键)`

`end`
`return 成功(map.set(表, 键, 值))`

`end`
**子表 = {}**

`if map.has(表, 键)`

**已有 = map.get(表, 键)**

`if 类型(已有) == "Map"`

**子表 = 已有**

`else`
`if 类型(已有) == "List" and 长度(已有) > 0 and 类型(已有[长度(已有) - 1]) == "Map"`

**尾位 = 长度(已有) - 1**

**尾写 = 写入路径(已有[尾位], 路径, 下标 + 1, 值)**

`if not 尾写.ok`

`return 尾写`

`end`
**新表 = []**

**位 = 0**

`while 位 < 尾位`

**新表 = list.append(新表, 已有[位])**

**位 = 位 + 1**

`end`
**新表 = list.append(新表, 尾写.value)**

`return 成功(map.set(表, 键, 新表))`

`else`
`if true`

`return 失败("toml.type_conflict", "路径中间节点不是表: " + 键)`

`end`
`end`
`end`
`end`
**子写 = 写入路径(子表, 路径, 下标 + 1, 值)**

`if not 子写.ok`

`return 子写`

`end`
`return 成功(map.set(表, 键, 子写.value))`

## 确保表路径

`params(表, 路径, 下标)`

`if 下标 >= 长度(路径)`

`return 成功(表)`

`end`
**键 = 路径[下标]**

**子表 = {}**

`if map.has(表, 键)`

**已有 = map.get(表, 键)**

`if 类型(已有) == "Map"`

**子表 = 已有**

`else`
`if 类型(已有) == "List" and 长度(已有) > 0 and 类型(已有[长度(已有) - 1]) == "Map"`

**尾位 = 长度(已有) - 1**

**尾确保 = 确保表路径(已有[尾位], 路径, 下标 + 1)**

`if not 尾确保.ok`

`return 尾确保`

`end`
**新表 = []**

**位 = 0**

`while 位 < 尾位`

**新表 = list.append(新表, 已有[位])**

**位 = 位 + 1**

`end`
**新表 = list.append(新表, 尾确保.value)**

`return 成功(map.set(表, 键, 新表))`

`else`
`if true`

`return 失败("toml.type_conflict", "不能把标量重定义为表: " + 键)`

`end`
`end`
`end`
`end`
**子确保 = 确保表路径(子表, 路径, 下标 + 1)**

`if not 子确保.ok`

`return 子确保`

`end`
`return 成功(map.set(表, 键, 子确保.value))`

## 追加数组表

`params(表, 路径, 下标)`

**键 = 路径[下标]**

`if 下标 + 1 == 长度(路径)`

`if not map.has(表, 键)`

`return 成功(map.set(表, 键, [{}]))`

`end`
**已有 = map.get(表, 键)**

`if 类型(已有) != "List"`

`return 失败("toml.type_conflict", "不能把非数组重定义为数组表: " + 键)`

`end`
`return 成功(map.set(表, 键, list.append(已有, {})))`

`end`
**子表 = {}**

`if map.has(表, 键)`

**已有 = map.get(表, 键)**

`if 类型(已有) == "Map"`

**子表 = 已有**

`else`
`if 类型(已有) == "List" and 长度(已有) > 0 and 类型(已有[长度(已有) - 1]) == "Map"`

**尾位 = 长度(已有) - 1**

**尾追 = 追加数组表(已有[尾位], 路径, 下标 + 1)**

`if not 尾追.ok`

`return 尾追`

`end`
**新表 = []**

**位 = 0**

`while 位 < 尾位`

**新表 = list.append(新表, 已有[位])**

**位 = 位 + 1**

`end`
**新表 = list.append(新表, 尾追.value)**

`return 成功(map.set(表, 键, 新表))`

`else`
`if true`

`return 失败("toml.type_conflict", "数组表父路径不是表: " + 键)`

`end`
`end`
`end`
`end`
**子追 = 追加数组表(子表, 路径, 下标 + 1)**

`if not 子追.ok`

`return 子追`

`end`
`return 成功(map.set(表, 键, 子追.value))`

## 解析内联表

`params(点, 位置)`

**当前 = 跳过水平空白(点, 位置 + 1)**

**表 = {}**

`if 当前 < 长度(点) and 点[当前] == 125`

`return {ok: true, value: 表, next: 当前 + 1}`

`end`
**继续 = true**

`while 继续`

**键结果 = 解析键路径(点, 当前)**

`if not 键结果.ok`

`return 键结果`

`end`
**当前 = 跳过水平空白(点, 键结果.next)**

`if 当前 >= 长度(点) or 点[当前] != 61`

`return 失败("toml.invalid_syntax", "内联表键值缺少等号")`

`end`
**值结果 = 解析值(点, 跳过水平空白(点, 当前 + 1))**

`if not 值结果.ok`

`return 值结果`

`end`
**写 = 写入路径(表, 键结果.value, 0, 值结果.value)**

`if not 写.ok`

`return 写`

`end`
**表 = 写.value**

**当前 = 跳过水平空白(点, 值结果.next)**

`if 当前 >= 长度(点)`

`return 失败("toml.invalid_syntax", "内联表未闭合")`

`end`
`if 点[当前] == 125`

**当前 = 当前 + 1**

**继续 = false**

`else`
`if 点[当前] == 44`

**当前 = 跳过水平空白(点, 当前 + 1)**

`else`
`if true`

`return 失败("toml.invalid_syntax", "内联表项间缺少逗号或右花括号")`

`end`
`end`
`end`
`end`
`return {ok: true, value: 表, next: 当前}`

## 解析值

`params(点, 位置)`

**当前 = 跳过水平空白(点, 位置)**

`if 当前 >= 长度(点)`

`return 失败("toml.invalid_syntax", "缺少值")`

`end`
**码 = 点[当前]**

`if 码 == 34`

`return 解析双引号串(点, 当前)`

`end`
`if 码 == 39`

`return 解析单引号串(点, 当前)`

`end`
`if 码 == 91`

`return 解析数组(点, 当前)`

`end`
`if 码 == 123`

`return 解析内联表(点, 当前)`

`end`
`return 解析标量(点, 当前)`

## 解析

`params(内容)`

解析标准 TOML 文稿（表、嵌套表、数组表 [[...]]、点分键、内联表、数组、字符串、
整数、有限浮点、布尔与 ISO 日期时间），返回 {ok: true, value: Map}。
日期时间按显式数据边界输出为 ISO 文本；重复键返回 toml.duplicate_key。

`if 类型(内容) != "Text"`

`return 失败("toml.invalid_input", "TOML 输入必须是文本")`

`end`
**点 = text.codepoints(内容)**

**根表 = {}**

**当前前缀 = []**

**已显式表 = {}**

**位置 = 跳过空白与注释(点, 0)**

`while 位置 < 长度(点)`

`if 点[位置] == 91`

**是数组表 = 位置 + 1 < 长度(点) and 点[位置 + 1] == 91**

**键起 = 位置 + 1**

`if 是数组表`

**键起 = 位置 + 2**

`end`
**路径结果 = 解析键路径(点, 键起)**

`if not 路径结果.ok`

`return 路径结果`

`end`
**当前 = 跳过水平空白(点, 路径结果.next)**

`if 是数组表`

`if 当前 + 1 >= 长度(点) or 点[当前] != 93 or 点[当前 + 1] != 93`

`return 失败("toml.invalid_syntax", "数组表头缺少 ]]")`

`end`
**行尾 = 跳过行尾(点, 当前 + 2)**

`if not 行尾.ok`

`return 行尾`

`end`
**追加 = 追加数组表(根表, 路径结果.value, 0)**

`if not 追加.ok`

`return 追加`

`end`
**根表 = 追加.value**

**当前前缀 = 路径结果.value**

**位置 = 跳过空白与注释(点, 行尾.value)**

`else`
`if true`

`if 当前 >= 长度(点) or 点[当前] != 93`

`return 失败("toml.invalid_syntax", "表头缺少 ]")`

`end`
**行尾 = 跳过行尾(点, 当前 + 1)**

`if not 行尾.ok`

`return 行尾`

`end`
**表键 = ""**

**位 = 0**

`while 位 < 长度(路径结果.value)`

`if 位 > 0`

**表键 = 表键 + text.from_codepoint(0)**

`end`
**表键 = 表键 + 路径结果.value[位]**

**位 = 位 + 1**

`end`
`if map.has(已显式表, 表键)`

`return 失败("toml.duplicate_key", "重复定义表头")`

`end`
**已显式表 = map.set(已显式表, 表键, true)**

**确保 = 确保表路径(根表, 路径结果.value, 0)**

`if not 确保.ok`

`return 确保`

`end`
**根表 = 确保.value**

**当前前缀 = 路径结果.value**

**位置 = 跳过空白与注释(点, 行尾.value)**

`end`
`end`
`else`
`if true`

**键结果 = 解析键路径(点, 位置)**

`if not 键结果.ok`

`return 键结果`

`end`
**当前 = 跳过水平空白(点, 键结果.next)**

`if 当前 >= 长度(点) or 点[当前] != 61`

`return 失败("toml.invalid_syntax", "键值定义缺少 =")`

`end`
**值结果 = 解析值(点, 当前 + 1)**

`if not 值结果.ok`

`return 值结果`

`end`
**行尾 = 跳过行尾(点, 值结果.next)**

`if not 行尾.ok`

`return 行尾`

`end`
**全路径 = list.concat(当前前缀, 键结果.value)**

**写 = 写入路径(根表, 全路径, 0, 值结果.value)**

`if not 写.ok`

`return 写`

`end`
**根表 = 写.value**

**位置 = 跳过空白与注释(点, 行尾.value)**

`end`
`end`
`end`
`return 成功(根表)`

## 格式化字符串

`params(内容)`

**点 = text.codepoints(内容)**

**`结果 = "\""`**

**下标 = 0**

`while 下标 < 长度(点)`

**码 = 点[下标]**

`if 码 == 34`

**`结果 = 结果 + "\\\""`**

`else`
`if 码 == 92`

**`结果 = 结果 + "\\\\"`**

`else`
`if 码 == 10`

**`结果 = 结果 + "\\n"`**

`else`
`if 码 == 9`

**`结果 = 结果 + "\\t"`**

`else`
`if 码 == 13`

**`结果 = 结果 + "\\r"`**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(码)**

`end`
`end`
`end`
`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
``return 结果 + "\""``

## 格式化键段

`params(键)`

**点 = text.codepoints(键)**

`if 长度(点) == 0`

`return 格式化字符串(键)`

`end`
**可裸 = true**

**下标 = 0**

`while 下标 < 长度(点) and 可裸`

`if not 是裸键字符(点[下标])`

**可裸 = false**

`end`
**下标 = 下标 + 1**

`end`
`if 可裸`

`return 键`

`end`
`return 格式化字符串(键)`

## 是表列表

`params(值)`

`if 类型(值) != "List" or 长度(值) == 0`

`return false`

`end`
**下标 = 0**

`while 下标 < 长度(值)`

`if 类型(值[下标]) != "Map"`

`return false`

`end`
**下标 = 下标 + 1**

`end`
`return true`

## 格式化内联值

`params(值)`

**类别 = 类型(值)**

`if 类别 == "Text"`

`return 成功(格式化字符串(值))`

`end`
`if 类别 == "Bool" or 类别 == "Int" or 类别 == "Float"`

`return 成功(文本(值))`

`end`
`if 类别 == "List"`

**部分 = []**

**下标 = 0**

`while 下标 < 长度(值)`

**项 = 格式化内联值(值[下标])**

`if not 项.ok`

`return 项`

`end`
**部分 = list.append(部分, 项.value)**

**下标 = 下标 + 1**

`end`
**拼 = "["**

**位 = 0**

`while 位 < 长度(部分)`

`if 位 > 0`

**拼 = 拼 + ", "**

`end`
**拼 = 拼 + 部分[位]**

**位 = 位 + 1**

`end`
`return 成功(拼 + "]")`

`end`
`if 类别 == "Map"`

**键表 = map.keys(值)**

**拼 = "{ "**

**位 = 0**

`while 位 < 长度(键表)`

`if 位 > 0`

**拼 = 拼 + ", "**

`end`
**当前键 = 键表[位]**

**项 = 格式化内联值(map.get(值, 当前键))**

`if not 项.ok`

`return 项`

`end`
**拼 = 拼 + 格式化键段(当前键) + " = " + 项.value**

**位 = 位 + 1**

`end`
`if 长度(键表) == 0`

`return 成功("{}")`

`end`
`return 成功(拼 + " }")`

`end`
`return 失败("toml.unsupported_value", "TOML 不支持的值类型（None 等无 TOML 表示）: " + 类别)`

## 格式化表节

`params(表, 前缀)`

**键表 = map.keys(表)**

**行表 = []**

**标量位 = 0**

`while 标量位 < 长度(键表)`

**键 = 键表[标量位]**

**值 = map.get(表, 键)**

`if 类型(值) != "Map" and not 是表列表(值)`

**编 = 格式化内联值(值)**

`if not 编.ok`

`return 编`

`end`
**行表 = list.append(行表, 格式化键段(键) + " = " + 编.value)**

`end`
**标量位 = 标量位 + 1**

`end`
**子位 = 0**

`while 子位 < 长度(键表)`

**键 = 键表[子位]**

**值 = map.get(表, 键)**

**子前缀 = 格式化键段(键)**

`if 前缀 != ""`

**子前缀 = 前缀 + "." + 格式化键段(键)**

`end`
`if 类型(值) == "Map"`

**行表 = list.append(行表, "[" + 子前缀 + "]")**

**子编 = 格式化表节(值, 子前缀)**

`if not 子编.ok`

`return 子编`

`end`
**行表 = list.concat(行表, 子编.value)**

`else`
`if 是表列表(值)`

**项位 = 0**

`while 项位 < 长度(值)`

**行表 = list.append(行表, "[[" + 子前缀 + "]]")**

**子编 = 格式化表节(值[项位], 子前缀)**

`if not 子编.ok`

`return 子编`

`end`
**行表 = list.concat(行表, 子编.value)**

**项位 = 项位 + 1**

`end`
`end`
`end`
**子位 = 子位 + 1**

`end`
`return 成功(行表)`

## 格式化

`params(根映射)`

把 Map 格式化为标准 TOML 文本，返回 {ok: true, value: Text}。
根非 Map 返回 toml.invalid_root，含 None 等不支持类型返回 toml.unsupported_value。

`if 类型(根映射) != "Map"`

`return 失败("toml.invalid_root", "TOML 根值必须是 Map")`

`end`
**行结果 = 格式化表节(根映射, "")**

`if not 行结果.ok`

`return 行结果`

`end`
**结果 = ""**

**下标 = 0**

`while 下标 < 长度(行结果.value)`

`if 下标 > 0`

**结果 = 结果 + "\n"**

`end`
**结果 = 结果 + 行结果.value[下标]**

**下标 = 下标 + 1**

`end`
`if 长度(行结果.value) > 0`

**结果 = 结果 + "\n"**

`end`
`return 成功(结果)`
