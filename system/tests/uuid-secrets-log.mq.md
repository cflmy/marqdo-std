---
import:
  uuid: "std:uuid"
  sec: "std:secrets"
  log: "std:log"
---

# @exec uuid_secrets_log

## main

**id1 = uuid.v4()**

**id2 = uuid.v4()**

**版本信息 = uuid.版本(id1.value)**

**坏uuid = uuid.版本("not-a-uuid")**

**hex8 = sec.十六进制令牌(8)**

**url9 = sec.URL安全令牌(9)**

**坏长 = sec.十六进制令牌(0)**

**常时真 = sec.常时比较("abc-123", "abc-123")**

**常时假 = sec.常时比较("abc-123", "abc-124")**

**脱敏短 = sec.脱敏("short", 4)**

**脱敏长 = sec.脱敏("super-secret-value", 4)**

**隐藏调试 = log.格式化("debug", "hidden")**

**显示调试 = log.格式化("debug", "shown-debug", {user: "alice", api_key: "sk-live-1234", nested: {token: "tok-999"}}, {min_level: "debug"})**

**输出标准 = log.输出("info", "hello-info", {secret: "do-not-leak"}, {stream: "stdout"})**

**输出错误 = log.输出("warn", "line1\nline2", {cookie: "sid=1"}, {stream: "stderr"})**

**坏级别 = log.格式化("trace", "x")**

**坏流 = log.输出("info", "x", None, {stream: "file"})**

`return {id1长: 长度(text.codepoints(id1.value)), id1合法: uuid.校验(id1.value), id不重复: id1.value != id2.value, 版本: 版本信息.value, 坏uuid码: 坏uuid.code, hex8长: 长度(text.codepoints(hex8.value)), url9长: 长度(text.codepoints(url9.value)), 坏长码: 坏长.code, 常时: [常时真, 常时假], 脱敏: [脱敏短, 脱敏长], 隐藏调试: 隐藏调试.value.emitted, 调试行: 显示调试.value.line, 嵌套脱敏: 显示调试.value.fields.nested.token, 标准输出: 输出标准.value.emitted, 错误输出: 输出错误.value.line, 坏级别码: 坏级别.code, 坏流码: 坏流.code}`
