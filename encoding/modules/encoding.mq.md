---
import:
  utf8: "./text/utf8.mq.md"
---

# @exec encoding

## 成功

`params(值)`

`return {ok: true, value: 值}`

## 失败

`params(代码, 消息)`

`return {ok: false, code: 代码, message: 消息}`

## 校验字节列表

`params(字节列表)`

`if 类型(字节列表) != "List"`

`return 失败("encoding.invalid_bytes", "输入必须是字节列表（List<Int>，元素 0..=255）")`

`end`
**下标 = 0**

`while 下标 < 长度(字节列表)`

**字节 = 字节列表[下标]**

`if 类型(字节) != "Int" or 字节 < 0 or 字节 > 255`

`return {ok: false, code: "encoding.invalid_byte", message: "第 " + 文本(下标) + " 项不是合法字节（0..=255）", index: 下标}`

`end`
**下标 = 下标 + 1**

`end`
`return 成功(字节列表)`

## 所需页数

`params(字节数)`

`if 字节数 <= 0`

`return 1`

`end`
**页数 = (字节数 + 65535) // 65536**

`if 页数 > 128`

`return 128`

`end`
`return 页数`

## 文本转字节

`params(内容)`

`if 类型(内容) != "Text"`

`return 失败("encoding.invalid_input", "输入必须是文本")`

`end`
**估算 = 长度(text.codepoints(内容)) * 4**

**页数 = 所需页数(估算)**

**内存 = memory.new(页数, 页数)**

**总长 = utf8.编码(内容, 内存, 0)**

**字节列表 = []**

**下标 = 0**

`while 下标 < 总长`

**字节列表 = list.append(字节列表, 内存[下标])**

**下标 = 下标 + 1**

`end`
`return 成功(字节列表)`

## 字节转文本

`params(字节列表)`

**校验 = 校验字节列表(字节列表)**

`if not 校验.ok`

`return 校验`

`end`
**总长 = 长度(字节列表)**

**页数 = 所需页数(总长)**

**内存 = memory.new(页数, 页数)**

**下标 = 0**

`while 下标 < 总长`

**`内存[下标] = 字节列表[下标]`**

**下标 = 下标 + 1**

`end`
`return utf8.解码(内存, 0, 总长)`

## b64字符

`params(值)`

`if 值 < 26`

`return text.from_codepoint(65 + 值)`

`end`
`if 值 < 52`

`return text.from_codepoint(97 + 值 - 26)`

`end`
`if 值 < 62`

`return text.from_codepoint(48 + 值 - 52)`

`end`
`if 值 == 62`

`return "+"`

`end`
`return "/"`

## b64值

`params(码点)`

`if 码点 >= 65 and 码点 <= 90`

`return 码点 - 65`

`end`
`if 码点 >= 97 and 码点 <= 122`

`return 码点 - 97 + 26`

`end`
`if 码点 >= 48 and 码点 <= 57`

`return 码点 - 48 + 52`

`end`
`if 码点 == 43`

`return 62`

`end`
`if 码点 == 47`

`return 63`

`end`
`return -1`

## base64编码字节

`params(字节列表)`

使用标准 RFC 4648 Base64（含 = 填充）编码字节列表，返回 {ok: true, value: Text}。

**校验 = 校验字节列表(字节列表)**

`if not 校验.ok`

`return 校验`

`end`
**总长 = 长度(字节列表)**

**结果 = ""**

**下标 = 0**

`while 下标 + 3 <= 总长`

**值 = 字节列表[下标] * 65536 + 字节列表[下标 + 1] * 256 + 字节列表[下标 + 2]**

**结果 = 结果 + b64字符(值 // 262144) + b64字符(值 // 4096 % 64) + b64字符(值 // 64 % 64) + b64字符(值 % 64)**

**下标 = 下标 + 3**

`end`
**剩余 = 总长 - 下标**

`if 剩余 == 1`

**值 = 字节列表[下标] * 65536**

**结果 = 结果 + b64字符(值 // 262144) + b64字符(值 // 4096 % 64) + "=="**

`else`
`if 剩余 == 2`

**值 = 字节列表[下标] * 65536 + 字节列表[下标 + 1] * 256**

**结果 = 结果 + b64字符(值 // 262144) + b64字符(值 // 4096 % 64) + b64字符(值 // 64 % 64) + "="**

`end`
`end`
`return 成功(结果)`

## base64解码字节

`params(内容)`

严格按标准 RFC 4648 Base64 解码为字节列表。拒绝非法长度、非法字符、非法填充与非零填充位。

`if 类型(内容) != "Text"`

`return 失败("encoding.invalid_input", "Base64 输入必须是文本")`

`end`
**点 = text.codepoints(内容)**

**总长 = 长度(点)**

`if 总长 % 4 != 0`

`return 失败("encoding.invalid_length", "Base64 长度必须是 4 的倍数")`

`end`
**结果 = []**

**下标 = 0**

`while 下标 < 总长`

**c0 = 点[下标]**

**c1 = 点[下标 + 1]**

**c2 = 点[下标 + 2]**

**c3 = 点[下标 + 3]**

`if c0 == 61 or c1 == 61`

`return 失败("encoding.invalid_padding", "Base64 填充位置非法")`

`end`
**v0 = b64值(c0)**

**v1 = b64值(c1)**

`if v0 < 0 or v1 < 0`

`return 失败("encoding.invalid_char", "Base64 含有非法字符")`

`end`
**是尾组 = 下标 + 4 == 总长**

`if c2 == 61`

`if not 是尾组 or c3 != 61`

`return 失败("encoding.invalid_padding", "Base64 填充位置非法")`

`end`
`if v1 % 16 != 0`

`return 失败("encoding.invalid_padding", "Base64 非规范填充位必须为零")`

`end`
**结果 = list.append(结果, v0 * 4 + v1 // 16)**

`else`
`if c3 == 61`

`if not 是尾组`

`return 失败("encoding.invalid_padding", "Base64 填充只能出现在末尾")`

`end`
**v2 = b64值(c2)**

`if v2 < 0`

`return 失败("encoding.invalid_char", "Base64 含有非法字符")`

`end`
`if v2 % 4 != 0`

`return 失败("encoding.invalid_padding", "Base64 非规范填充位必须为零")`

`end`
**组合 = v0 * 262144 + v1 * 4096 + v2 * 64**

**结果 = list.append(结果, 组合 // 65536)**

**结果 = list.append(结果, 组合 // 256 % 256)**

`else`
`if true`

**v2 = b64值(c2)**

**v3 = b64值(c3)**

`if v2 < 0 or v3 < 0`

`return 失败("encoding.invalid_char", "Base64 含有非法字符")`

`end`
**组合 = v0 * 262144 + v1 * 4096 + v2 * 64 + v3**

**结果 = list.append(结果, 组合 // 65536)**

**结果 = list.append(结果, 组合 // 256 % 256)**

**结果 = list.append(结果, 组合 % 256)**

`end`
`end`
`end`
**下标 = 下标 + 4**

`end`
`return 成功(结果)`

## base64编码文本

`params(内容)`

**字节 = 文本转字节(内容)**

`if not 字节.ok`

`return 字节`

`end`
`return base64编码字节(字节.value)`

## base64解码文本

`params(内容)`

**字节 = base64解码字节(内容)**

`if not 字节.ok`

`return 字节`

`end`
`return 字节转文本(字节.value)`

## hex字符

`params(半字节)`

`if 半字节 < 10`

`return text.from_codepoint(48 + 半字节)`

`end`
`return text.from_codepoint(97 + 半字节 - 10)`

## hex值

`params(码点)`

`if 码点 >= 48 and 码点 <= 57`

`return 码点 - 48`

`end`
`if 码点 >= 97 and 码点 <= 102`

`return 码点 - 97 + 10`

`end`
`if 码点 >= 65 and 码点 <= 70`

`return 码点 - 65 + 10`

`end`
`return -1`

## hex编码字节

`params(字节列表)`

把字节列表编码为小写十六进制文本。

**校验 = 校验字节列表(字节列表)**

`if not 校验.ok`

`return 校验`

`end`
**结果 = ""**

**下标 = 0**

`while 下标 < 长度(字节列表)`

**字节 = 字节列表[下标]**

**结果 = 结果 + hex字符(字节 // 16) + hex字符(字节 % 16)**

**下标 = 下标 + 1**

`end`
`return 成功(结果)`

## hex解码字节

`params(内容)`

把十六进制文本（不区分大小写）解码为字节列表。拒绝奇数长度与非法字符。

`if 类型(内容) != "Text"`

`return 失败("encoding.invalid_input", "Hex 输入必须是文本")`

`end`
**点 = text.codepoints(内容)**

**总长 = 长度(点)**

`if 总长 % 2 != 0`

`return 失败("encoding.invalid_length", "Hex 长度必须是偶数")`

`end`
**结果 = []**

**下标 = 0**

`while 下标 < 总长`

**高 = hex值(点[下标])**

**低 = hex值(点[下标 + 1])**

`if 高 < 0 or 低 < 0`

`return 失败("encoding.invalid_char", "Hex 含有非法字符")`

`end`
**结果 = list.append(结果, 高 * 16 + 低)**

**下标 = 下标 + 2**

`end`
`return 成功(结果)`

## hex编码文本

`params(内容)`

**字节 = 文本转字节(内容)**

`if not 字节.ok`

`return 字节`

`end`
`return hex编码字节(字节.value)`

## hex解码文本

`params(内容)`

**字节 = hex解码字节(内容)**

`if not 字节.ok`

`return 字节`

`end`
`return 字节转文本(字节.value)`

## b32字符

`params(值)`

`if 值 < 26`

`return text.from_codepoint(65 + 值)`

`end`
`return text.from_codepoint(50 + 值 - 26)`

## b32值

`params(码点)`

`if 码点 >= 65 and 码点 <= 90`

`return 码点 - 65`

`end`
`if 码点 >= 97 and 码点 <= 122`

`return 码点 - 97`

`end`
`if 码点 >= 50 and 码点 <= 55`

`return 码点 - 50 + 26`

`end`
`return -1`

## 二的幂

`params(指数)`

**结果 = 1**

**计数 = 0**

`while 计数 < 指数`

**结果 = 结果 * 2**

**计数 = 计数 + 1**

`end`
`return 结果`

## base32编码字节

`params(字节列表)`

使用标准 RFC 4648 Base32（A-Z、2-7 与 = 填充）编码字节列表。

**校验 = 校验字节列表(字节列表)**

`if not 校验.ok`

`return 校验`

`end`
**结果 = ""**

**缓冲 = 0**

**位数 = 0**

**下标 = 0**

`while 下标 < 长度(字节列表)`

**缓冲 = 缓冲 * 256 + 字节列表[下标]**

**位数 = 位数 + 8**

`while 位数 >= 5`

**位数 = 位数 - 5**

**除数 = 二的幂(位数)**

**索引 = 缓冲 // 除数**

**缓冲 = 缓冲 % 除数**

**结果 = 结果 + b32字符(索引)**

`end`
**下标 = 下标 + 1**

`end`
`if 位数 > 0`

**结果 = 结果 + b32字符(缓冲 * 二的幂(5 - 位数))**

`end`
`while 长度(text.codepoints(结果)) % 8 != 0`

**结果 = 结果 + "="**

`end`
`return 成功(结果)`

## base32解码字节

`params(内容)`

严格按标准 RFC 4648 Base32 解码为字节列表（接受大小写）。拒绝非法长度、非法字符与非法填充。

`if 类型(内容) != "Text"`

`return 失败("encoding.invalid_input", "Base32 输入必须是文本")`

`end`
**点 = text.codepoints(内容)**

**总长 = 长度(点)**

`if 总长 % 8 != 0`

`return 失败("encoding.invalid_length", "Base32 长度必须是 8 的倍数")`

`end`
**结果 = []**

**缓冲 = 0**

**位数 = 0**

**遇填充 = false**

**填充数 = 0**

**下标 = 0**

`while 下标 < 总长`

**码点 = 点[下标]**

`if 码点 == 61`

**遇填充 = true**

**填充数 = 填充数 + 1**

`else`
`if 遇填充`

`return 失败("encoding.invalid_padding", "Base32 填充后不能再出现数据字符")`

`end`
**值 = b32值(码点)**

`if 值 < 0`

`return 失败("encoding.invalid_char", "Base32 含有非法字符")`

`end`
**缓冲 = 缓冲 * 32 + 值**

**位数 = 位数 + 5**

`if 位数 >= 8`

**位数 = 位数 - 8**

**除数 = 二的幂(位数)**

**结果 = list.append(结果, 缓冲 // 除数)**

**缓冲 = 缓冲 % 除数**

`end`
`end`
**下标 = 下标 + 1**

`end`
`if 填充数 != 0 and 填充数 != 1 and 填充数 != 3 and 填充数 != 4 and 填充数 != 6`

`return 失败("encoding.invalid_padding", "Base32 填充数量非法")`

`end`
`if 缓冲 != 0`

`return 失败("encoding.invalid_padding", "Base32 非规范填充位必须为零")`

`end`
`return 成功(结果)`

## base32编码文本

`params(内容)`

**字节 = 文本转字节(内容)**

`if not 字节.ok`

`return 字节`

`end`
`return base32编码字节(字节.value)`

## base32解码文本

`params(内容)`

**字节 = base32解码字节(内容)**

`if not 字节.ok`

`return 字节`

`end`
`return 字节转文本(字节.value)`
