
# @exec log

## 转小写ASCII

`params(内容)`

**点 = text.codepoints(内容)**

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(点)`

**码 = 点[下标]**

`if 码 >= 65 and 码 <= 90`

**结果 = 结果 + text.from_codepoint(码 + 32)**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(码)**

`end`
`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 包含子串

`params(主串, 子串)`

**点 = text.codepoints(主串)**

**子点 = text.codepoints(子串)**

`if 长度(子点) == 0`

`return true`

`end`
`if 长度(子点) > 长度(点)`

`return false`

`end`
**位 = 0**

`while 位 <= 长度(点) - 长度(子点)`

**偏 = 0**

**等 = true**

`while 偏 < 长度(子点) and 等`

`if 点[位 + 偏] != 子点[偏]`

**等 = false**

`end`
**偏 = 偏 + 1**

`end`
`if 等`

`return true`

`end`
**位 = 位 + 1**

`end`
`return false`

## 级别序号

`params(级别)`

`if 类型(级别) != "Text"`

`return -1`

`end`
**低 = 转小写ASCII(级别)**

`if 低 == "debug"`

`return 10`

`end`
`if 低 == "info"`

`return 20`

`end`
`if 低 == "warn" or 低 == "warning"`

`return 30`

`end`
`if 低 == "error"`

`return 40`

`end`
`return -1`

## 规范级别名

`params(序号)`

`if 序号 == 10`

`return "DEBUG"`

`end`
`if 序号 == 20`

`return "INFO"`

`end`
`if 序号 == 30`

`return "WARN"`

`end`
`return "ERROR"`

## 是敏感键

`params(键, 额外词)`

**低 = 转小写ASCII(键)**

**内置 = ["secret", "token", "password", "passwd", "api_key", "apikey", "authorization", "cookie", "credential", "private_key"]**

**下标 = 0**

`while 下标 < 长度(内置)`

`if 包含子串(低, 内置[下标])`

`return true`

`end`
**下标 = 下标 + 1**

`end`
**下标 = 0**

`while 下标 < 长度(额外词)`

**词 = 额外词[下标]**

`if 类型(词) == "Text" and 词 != "" and 包含子串(低, 转小写ASCII(词))`

`return true`

`end`
**下标 = 下标 + 1**

`end`
`return false`

## 清洗文本

`params(内容)`

把换行与控制字符转义，防止日志注入伪造多行记录。

**点 = text.codepoints(内容)**

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(点)`

**码 = 点[下标]**

`if 码 == 10`

**`结果 = 结果 + "\\n"`**

`else`
`if 码 == 13`

**`结果 = 结果 + "\\r"`**

`else`
`if 码 == 9`

**`结果 = 结果 + "\\t"`**

`else`
`if 码 < 32 or 码 == 127`

**结果 = 结果 + "?"**

`else`
`if true`

**结果 = 结果 + text.from_codepoint(码)**

`end`
`end`
`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 脱敏字段

`params(字段, 额外词)`

**结果 = {}**

**键表 = map.keys(字段)**

**下标 = 0**

`while 下标 < 长度(键表)`

**键 = 键表[下标]**

`if 是敏感键(键, 额外词)`

**`结果 = map.set(结果, 键, "<redacted>")`**

`else`
`if true`

**值 = map.get(字段, 键)**

`if 类型(值) == "Map"`

**结果 = map.set(结果, 键, 脱敏字段(值, 额外词))**

`else`
`if 类型(值) == "Text"`

**结果 = map.set(结果, 键, 清洗文本(值))**

`else`
`if true`

**结果 = map.set(结果, 键, 值)**

`end`
`end`
`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 值转文本

`params(值)`

**类别 = 类型(值)**

`if 类别 == "Text"`

`return 清洗文本(值)`

`end`
`if 类别 == "None"`

`return "None"`

`end`
`if 类别 == "Bool" or 类别 == "Int" or 类别 == "Float"`

`return 文本(值)`

`end`
`if 类别 == "List"`

**结果 = "["**

**下标 = 0**

`while 下标 < 长度(值)`

`if 下标 > 0`

**结果 = 结果 + ","**

`end`
**结果 = 结果 + 值转文本(值[下标])**

**下标 = 下标 + 1**

`end`
`return 结果 + "]"`

`end`
`if 类别 == "Map"`

**结果 = "{"**

**键表 = map.keys(值)**

**下标 = 0**

`while 下标 < 长度(键表)`

`if 下标 > 0`

**结果 = 结果 + ","**

`end`
**当前键 = 键表[下标]**

**结果 = 结果 + 清洗文本(当前键) + ":" + 值转文本(map.get(值, 当前键))**

**下标 = 下标 + 1**

`end`
`return 结果 + "}"`

`end`
`return "<" + 类别 + ">"`

## 格式化

`params(级别, 消息, 字段 = None, 选项 = None)`

构造分级结构化日志记录并自动脱敏敏感字段（token/password/secret/api_key/authorization 等），
同时转义控制字符防日志注入。选项支持 min_level（默认 info）与 redact_keys（额外敏感词列表）。

**级号 = 级别序号(级别)**

`if 级号 < 0`

`return {ok: false, code: "log.invalid_level", message: "日志级别仅支持 debug、info、warn 或 error"}`

`end`
`if 类型(消息) != "Text"`

`return {ok: false, code: "log.invalid_message", message: "日志消息必须是文本"}`

`end`
**阈值 = 20**

**额外词 = []**

`if 选项 != None`

`if 类型(选项) != "Map"`

`return {ok: false, code: "log.invalid_options", message: "日志选项必须是 Map 或 None"}`

`end`
`if map.has(选项, "min_level")`

**阈号 = 级别序号(map.get(选项, "min_level"))**

`if 阈号 < 0`

`return {ok: false, code: "log.invalid_level", message: "min_level 仅支持 debug、info、warn 或 error"}`

`end`
**阈值 = 阈号**

`end`
`if map.has(选项, "redact_keys")`

**词表 = map.get(选项, "redact_keys")**

`if 类型(词表) != "List"`

`return {ok: false, code: "log.invalid_options", message: "redact_keys 必须是文本列表"}`

`end`
**额外词 = 词表**

`end`
`end`
**规范级 = 规范级别名(级号)**

`if 级号 < 阈值`

`return {ok: true, value: {emitted: false, level: 规范级, message: "", fields: {}, line: ""}}`

`end`
**安全字段 = {}**

`if 字段 != None`

`if 类型(字段) != "Map"`

`return {ok: false, code: "log.invalid_fields", message: "日志字段必须是 Map 或 None"}`

`end`
**安全字段 = 脱敏字段(字段, 额外词)**

`end`
**安全消息 = 清洗文本(消息)**

**行 = "[" + 规范级 + "] " + 安全消息**

**键表 = map.keys(安全字段)**

**下标 = 0**

`while 下标 < 长度(键表)`

**键 = 键表[下标]**

**行 = 行 + " " + 清洗文本(键) + "=" + 值转文本(map.get(安全字段, 键))**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: {emitted: true, level: 规范级, message: 安全消息, fields: 安全字段, line: 行}}`

## 写入UTF8到内存

`params(内容, 内存)`

**点 = text.codepoints(内容)**

**下标 = 0**

**偏移 = 0**

`while 下标 < 长度(点)`

**码点 = 点[下标]**

`if 码点 < 128`

**`内存[偏移] = 码点`**

**偏移 = 偏移 + 1**

`else`
`if 码点 < 2048`

**`内存[偏移] = 192 + 码点 // 64`**

**`内存[偏移 + 1] = 128 + 码点 % 64`**

**偏移 = 偏移 + 2**

`else`
`if 码点 < 65536`

**`内存[偏移] = 224 + 码点 // 4096`**

**`内存[偏移 + 1] = 128 + 码点 // 64 % 64`**

**`内存[偏移 + 2] = 128 + 码点 % 64`**

**偏移 = 偏移 + 3**

`else`
`if true`

**`内存[偏移] = 240 + 码点 // 262144`**

**`内存[偏移 + 1] = 128 + 码点 // 4096 % 64`**

**`内存[偏移 + 2] = 128 + 码点 // 64 % 64`**

**`内存[偏移 + 3] = 128 + 码点 % 64`**

**偏移 = 偏移 + 4**

`end`
`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`return 偏移`

## 输出

`params(级别, 消息, 字段 = None, 选项 = None)`

把分级脱敏后的日志行写入 stderr（默认）或 stdout（选项 {stream: "stdout"}）。
级别低于 min_level 时不产生输出；不吞掉底层流写入错误。

**流名 = "stderr"**

`if 选项 != None and 类型(选项) == "Map" and map.has(选项, "stream")`

**指流 = map.get(选项, "stream")**

`if 指流 != "stderr" and 指流 != "stdout"`

`return {ok: false, code: "log.invalid_stream", message: "日志输出流仅支持 stderr 或 stdout"}`

`end`
**流名 = 指流**

`end`
**格式 = 格式化(级别, 消息, 字段, 选项)**

`if not 格式.ok`

`return 格式`

`end`
`if not 格式.value.emitted`

`return {ok: true, value: {emitted: false, stream: 流名, count: 0, line: ""}}`

`end`
**整行 = 格式.value.line + "\n"**

**页 = (长度(text.codepoints(整行)) * 4 + 65535) // 65536**

`if 页 < 1`

**页 = 1**

`end`
**内存 = memory.new(页, 页)**

**总长 = 写入UTF8到内存(整行, 内存)**

**流 = resource.open("stdio", 流名, ["write"])**

**已写 = 0**

**错误 = None**

`while 已写 < 总长 and 错误 == None`

**本次 = resource.write(流, 内存, 已写, 总长 - 已写)**

`if not 本次.ok`

**错误 = 本次**

`else`
`if 本次.value.count == 0`

**错误 = {ok: false, code: "log.write_zero", message: "日志写入未推进"}**

`else`
`if true`

**已写 = 已写 + 本次.value.count**

`end`
`end`
`end`
`end`
**关闭 = resource.close(流)**

`if 错误 != None`

`return 错误`

`end`
`if not 关闭.ok`

`return 关闭`

`end`
`return {ok: true, value: {emitted: true, stream: 流名, count: 总长, line: 格式.value.line}}`
