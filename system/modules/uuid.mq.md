---
import:
  rand: "./random.mq.md"
---

# @exec uuid

## 十六进制字符

`params(值)`

`if 值 < 10`

`return text.from_codepoint(48 + 值)`

`end`
`return text.from_codepoint(97 + 值 - 10)`

## 字节转十六进制

`params(字节)`

`return 十六进制字符(字节 // 16) + 十六进制字符(字节 % 16)`

## 十六进制值

`params(码)`

`if 码 >= 48 and 码 <= 57`

`return 码 - 48`

`end`
`if 码 >= 97 and 码 <= 102`

`return 码 - 97 + 10`

`end`
`if 码 >= 65 and 码 <= 70`

`return 码 - 65 + 10`

`end`
`return -1`

## v4

`params()`

使用 OS 随机熵生成 RFC 4122 UUID v4（小写 8-4-4-4-12 格式），返回 {ok: true, value: Text}。
需要宿主显式 --allow-random 授权；未授权或 pure/strict 模式由宿主以 permission.denied 拒绝，不吞掉错误。

**熵 = rand.字节(16)**

`if not 熵.ok`

`return 熵`

`end`
**b = 熵.value**

**b6 = b[6] % 16 + 64**

**b8 = b[8] % 64 + 128**

**结果 = ""**

**下标 = 0**

`while 下标 < 16`

`if 下标 == 4 or 下标 == 6 or 下标 == 8 or 下标 == 10`

**结果 = 结果 + "-"**

`end`
**字节 = b[下标]**

`if 下标 == 6`

**字节 = b6**

`else`
`if 下标 == 8`

**字节 = b8**

`end`
`end`
**结果 = 结果 + 字节转十六进制(字节)**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: 结果}`

## 校验

`params(内容)`

判断文本是否符合标准 36 字符 UUID 格式（8-4-4-4-12 十六进制与连字符）。

`if 类型(内容) != "Text"`

`return false`

`end`
**点 = text.codepoints(内容)**

`if 长度(点) != 36`

`return false`

`end`
**下标 = 0**

`while 下标 < 36`

`if 下标 == 8 or 下标 == 13 or 下标 == 18 or 下标 == 23`

`if 点[下标] != 45`

`return false`

`end`
`else`
`if 十六进制值(点[下标]) < 0`

`return false`

`end`
`end`
**下标 = 下标 + 1**

`end`
`return true`

## 版本

`params(内容)`

解析有效 UUID 的版本号与变体（rfc4122/ncs/microsoft/future），非法输入返回 uuid.invalid。

`if not 校验(内容)`

`return {ok: false, code: "uuid.invalid", message: "输入不是合法的 36 字符 UUID"}`

`end`
**点 = text.codepoints(内容)**

**版本号 = 十六进制值(点[14])**

**变体半字节 = 十六进制值(点[19])**

**变体 = "future"**

`if 变体半字节 < 8`

**变体 = "ncs"**

`else`
`if 变体半字节 < 12`

**变体 = "rfc4122"**

`else`
`if 变体半字节 < 14`

**变体 = "microsoft"**

`end`
`end`
`end`
`return {ok: true, value: {version: 版本号, variant: 变体}}`
