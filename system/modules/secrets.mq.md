---
import:
  rand: "./random.mq.md"
---

# @exec secrets

## 十六进制字符

`params(值)`

`if 值 < 10`

`return text.from_codepoint(48 + 值)`

`end`
`return text.from_codepoint(97 + 值 - 10)`

## urlbase64字符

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

`return "-"`

`end`
`return "_"`

## 随机字节

`params(数量 = 32)`

从 OS 熵源读取 1..=65536 个安全随机字节，需要 --allow-random 授权。

`if 类型(数量) != "Int" or 数量 < 1 or 数量 > 65536`

`return {ok: false, code: "secrets.invalid_length", message: "随机字节数量必须是 1..=65536 的整数"}`

`end`
`return rand.字节(数量)`

## 十六进制令牌

`params(字节数 = 32)`

生成长度为 2 * 字节数 的小写十六进制随机令牌，需要 --allow-random 授权。

**熵 = 随机字节(字节数)**

`if not 熵.ok`

`return 熵`

`end`
**字节表 = 熵.value**

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(字节表)`

**字节 = 字节表[下标]**

**结果 = 结果 + 十六进制字符(字节 // 16) + 十六进制字符(字节 % 16)**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: 结果}`

## URL安全令牌

`params(字节数 = 32)`

生成无填充 RFC 4648 base64url 随机令牌（字符集 A-Z、a-z、0-9、-、_），需要 --allow-random 授权。

**熵 = 随机字节(字节数)**

`if not 熵.ok`

`return 熵`

`end`
**字节表 = 熵.value**

**总长 = 长度(字节表)**

**结果 = ""**

**下标 = 0**

`while 下标 + 3 <= 总长`

**值 = 字节表[下标] * 65536 + 字节表[下标 + 1] * 256 + 字节表[下标 + 2]**

**结果 = 结果 + urlbase64字符(值 // 262144) + urlbase64字符(值 // 4096 % 64) + urlbase64字符(值 // 64 % 64) + urlbase64字符(值 % 64)**

**下标 = 下标 + 3**

`end`
**剩余 = 总长 - 下标**

`if 剩余 == 1`

**值 = 字节表[下标] * 65536**

**结果 = 结果 + urlbase64字符(值 // 262144) + urlbase64字符(值 // 4096 % 64)**

`else`
`if 剩余 == 2`

**值 = 字节表[下标] * 65536 + 字节表[下标 + 1] * 256**

**结果 = 结果 + urlbase64字符(值 // 262144) + urlbase64字符(值 // 4096 % 64) + urlbase64字符(值 // 64 % 64)**

`end`
`end`
`return {ok: true, value: 结果}`

## 常时比较

`params(甲, 乙)`

对两段文本按 Unicode 标量逐项完整比较，不因中间字符不同提前返回。

`if 类型(甲) != "Text" or 类型(乙) != "Text"`

`return false`

`end`
**左 = text.codepoints(甲)**

**右 = text.codepoints(乙)**

`if 长度(左) != 长度(右)`

`return false`

`end`
**差异 = 0**

**下标 = 0**

`while 下标 < 长度(左)`

`if 左[下标] != 右[下标]`

**差异 = 差异 + 1**

`end`
**下标 = 下标 + 1**

`end`
`return 差异 == 0`

## 脱敏

`params(内容, 保留尾部 = 0)`

对敏感文本执行脱敏；保留尾部为 0 或文本长度不足 保留尾部 + 4 时统一返回 <redacted>，避免泄漏短密钥。

`if 类型(内容) != "Text"`

`return "<redacted>"`

`end`
`if 类型(保留尾部) != "Int" or 保留尾部 <= 0`

`return "<redacted>"`

`end`
**点 = text.codepoints(内容)**

`if 长度(点) < 保留尾部 + 4`

`return "<redacted>"`

`end`
**尾部 = ""**

**下标 = 长度(点) - 保留尾部**

`while 下标 < 长度(点)`

**尾部 = 尾部 + text.from_codepoint(点[下标])**

**下标 = 下标 + 1**

`end`
`return "***" + 尾部`
