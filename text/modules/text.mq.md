---
import:
  utf8: "./text/utf8.mq.md"
---

# @exec text
## utf8编码

`params(文本, 内存, 基址)`

把 Unicode 标量序列按 UTF-8 写入 Memory，返回字节长度。

`return utf8.编码(文本, 内存, 基址)`

## 成功

`params(值)`

`return {ok: true, value: 值}`

## 失败

`params(代码, 消息)`

`return {ok: false, code: 代码, message: 消息}`

## 是空白码点

`params(码点)`

`return 码点 == 9 or 码点 == 10 or 码点 == 11 or 码点 == 12 or 码点 == 13 or 码点 == 32 or 码点 == 133 or 码点 == 160 or 码点 == 5760 or (码点 >= 8192 and 码点 <= 8202) or 码点 == 8232 or 码点 == 8233 or 码点 == 8239 or 码点 == 8287 or 码点 == 12288`

## 片段文本

`params(点, 起点, 终点)`

**结果 = ""**

**下标 = 起点**

`while 下标 < 终点`

**结果 = 结果 + text.from_codepoint(点[下标])**

**下标 = 下标 + 1**

`end`
`return 结果`

## 子串匹配

`params(点, 位置, 子点)`

`if 位置 + 长度(子点) > 长度(点)`

`return false`

`end`
**偏移 = 0**

`while 偏移 < 长度(子点)`

`if 点[位置 + 偏移] != 子点[偏移]`

`return false`

`end`
**偏移 = 偏移 + 1**

`end`
`return true`

## 去空白

`params(文本)`

去除文本首尾的 Unicode 空白字符（含 ASCII 空白、不换行空格与全角空格）。

**点 = text.codepoints(文本)**

**起 = 0**

**终 = 长度(点)**

`while 起 < 终 and 是空白码点(点[起])`

**起 = 起 + 1**

`end`
`while 终 > 起 and 是空白码点(点[终 - 1])`

**终 = 终 - 1**

`end`
`return 片段文本(点, 起, 终)`

## 分割

`params(文本, 分隔符)`

按字面分隔符拆分文本，返回 {ok: true, value: List<Text>}。
空分隔符返回可恢复错误 text.empty_separator；若需拆分 Unicode 标量请使用 text.codepoints。

**点 = text.codepoints(文本)**

**分点 = text.codepoints(分隔符)**

`if 长度(分点) == 0`

`return 失败("text.empty_separator", "分隔符不能为空；若需拆分 Unicode 码点请使用 text.codepoints")`

`end`
**结果 = []**

**段起 = 0**

**位置 = 0**

`while 位置 <= 长度(点) - 长度(分点)`

`if 子串匹配(点, 位置, 分点)`

**结果 = list.append(结果, 片段文本(点, 段起, 位置))**

**位置 = 位置 + 长度(分点)**

**段起 = 位置**

`else`
`if true`

**位置 = 位置 + 1**

`end`
`end`
`end`
**结果 = list.append(结果, 片段文本(点, 段起, 长度(点)))**

`return 成功(结果)`

## 连接

`params(列表, 分隔符)`

使用分隔符连接列表元素；非文本元素按 文本(项) 转换。

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(列表)`

`if 下标 > 0`

**结果 = 结果 + 分隔符**

`end`
**结果 = 结果 + 文本(列表[下标])**

**下标 = 下标 + 1**

`end`
`return 结果`

## 包含

`params(文本, 子串)`

判断文本是否包含字面子串（空子串恒为 true）。

**点 = text.codepoints(文本)**

**子点 = text.codepoints(子串)**

`if 长度(子点) == 0`

`return true`

`end`
`if 长度(子点) > 长度(点)`

`return false`

`end`
**位置 = 0**

`while 位置 <= 长度(点) - 长度(子点)`

`if 子串匹配(点, 位置, 子点)`

`return true`

`end`
**位置 = 位置 + 1**

`end`
`return false`

## 前缀为

`params(文本, 前缀)`

判断文本是否以字面前缀开头。

**点 = text.codepoints(文本)**

**前点 = text.codepoints(前缀)**

`return 子串匹配(点, 0, 前点)`

## 后缀为

`params(文本, 后缀)`

判断文本是否以字面后缀结尾。

**点 = text.codepoints(文本)**

**后点 = text.codepoints(后缀)**

`if 长度(后点) > 长度(点)`

`return false`

`end`
`return 子串匹配(点, 长度(点) - 长度(后点), 后点)`

## 替换

`params(文本, 旧串, 新串, 次数 = None)`

按字面子串从左到右不重叠替换；次数为 None 表示全部替换，次数为 0 原样返回。
空旧串返回 text.empty_pattern，非法次数返回 text.invalid_count。

**点 = text.codepoints(文本)**

**旧点 = text.codepoints(旧串)**

`if 长度(旧点) == 0`

`return 失败("text.empty_pattern", "旧串不能为空；请提供非空字面子串")`

`end`
**限制 = -1**

`if 次数 != None`

`if 类型(次数) != "Int" or 次数 < 0`

`return 失败("text.invalid_count", "替换次数必须是非负整数或 None")`

`end`
**限制 = 次数**

`end`
`if 限制 == 0`

`return 成功(文本)`

`end`
**结果 = ""**

**段起 = 0**

**位置 = 0**

**已替 = 0**

`while 位置 <= 长度(点) - 长度(旧点) and (限制 < 0 or 已替 < 限制)`

`if 子串匹配(点, 位置, 旧点)`

**结果 = 结果 + 片段文本(点, 段起, 位置) + 新串**

**位置 = 位置 + 长度(旧点)**

**段起 = 位置**

**已替 = 已替 + 1**

`else`
`if true`

**位置 = 位置 + 1**

`end`
`end`
`end`
**结果 = 结果 + 片段文本(点, 段起, 长度(点))**

`return 成功(结果)`

## 转大写

`params(文本)`

把 ASCII、Latin-1 小写字母与 ß（转 SS）转为大写，其余 Unicode 标量保持不变。

**点 = text.codepoints(文本)**

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(点)`

**码点 = 点[下标]**

`if 码点 >= 97 and 码点 <= 122`

**结果 = 结果 + text.from_codepoint(码点 - 32)**

`else`
`if 码点 == 223`

**结果 = 结果 + "SS"**

`else`
`if (码点 >= 224 and 码点 <= 246) or (码点 >= 248 and 码点 <= 254)`

**结果 = 结果 + text.from_codepoint(码点 - 32)**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(码点)**

`end`
`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 转小写

`params(文本)`

把 ASCII 与 Latin-1 大写字母转为小写，其余 Unicode 标量保持不变。

**点 = text.codepoints(文本)**

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(点)`

**码点 = 点[下标]**

`if 码点 >= 65 and 码点 <= 90`

**结果 = 结果 + text.from_codepoint(码点 + 32)**

`else`
`if (码点 >= 192 and 码点 <= 214) or (码点 >= 216 and 码点 <= 222)`

**结果 = 结果 + text.from_codepoint(码点 + 32)**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(码点)**

`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 重复

`params(文本, 次数)`

按非负整数次数重复文本，上限 10000。非法次数返回 text.invalid_count 或 text.repeat_too_large。

`if 类型(次数) != "Int" or 次数 < 0`

`return 失败("text.invalid_count", "重复次数必须是非负整数")`

`end`
`if 次数 > 10000`

`return 失败("text.repeat_too_large", "重复次数超过上限 10000")`

`end`
**结果 = ""**

**计数 = 0**

`while 计数 < 次数`

**结果 = 结果 + 文本**

**计数 = 计数 + 1**

`end`
`return 成功(结果)`

## 生成填充

`params(填点, 数量)`

**结果 = ""**

**下标 = 0**

**周期 = 长度(填点)**

`while 下标 < 数量`

**结果 = 结果 + text.from_codepoint(填点[下标 % 周期])**

**下标 = 下标 + 1**

`end`
`return 结果`

## 填充

`params(文本, 宽度, 填充字符 = " ", 对齐 = "left")`

按 Unicode 标量数把文本填充到目标宽度；对齐仅接受 left、right 或 center。
文本长度不小于目标宽度时原样返回。

`if 类型(宽度) != "Int" or 宽度 < 0`

`return 失败("text.invalid_width", "目标宽度必须是非负整数")`

`end`
**实际填充 = 填充字符**

`if 实际填充 == None`

**实际填充 = " "**

`end`
**实际对齐 = 对齐**

`if 实际对齐 == None`

**实际对齐 = "left"**

`end`
`if 类型(实际填充) != "Text"`

`return 失败("text.invalid_fill", "填充字符必须是文本")`

`end`
**填点 = text.codepoints(实际填充)**

`if 长度(填点) == 0`

`return 失败("text.empty_fill", "填充字符不能为空")`

`end`
`if 实际对齐 != "left" and 实际对齐 != "right" and 实际对齐 != "center"`

`return 失败("text.invalid_align", "对齐方式仅支持 left、right 或 center")`

`end`
**点 = text.codepoints(文本)**

`if 长度(点) >= 宽度`

`return 成功(文本)`

`end`
**缺口 = 宽度 - 长度(点)**

`if 实际对齐 == "right"`

`return 成功(生成填充(填点, 缺口) + 文本)`

`end`
`if 实际对齐 == "center"`

**左宽 = 缺口 // 2**

**右宽 = 缺口 - 左宽**

`return 成功(生成填充(填点, 左宽) + 文本 + 生成填充(填点, 右宽))`

`end`
`return 成功(文本 + 生成填充(填点, 缺口))`
