---
import:
  toml: "std:data/toml"
---

# @exec toml_test

## main

**`基础 = toml.解析("name = \"marqdo\"\ncount = 2\n[pkg]\nver = \"1\"\n")`**

**`复杂文本 = "# comment\n[app]\ninline = { ok = true, n = 1_000 }\nreleased = 2026-12-17\nts = 2026-12-17T13:45:00+08:00\n[[workers]]\nname = 'one'\n[[workers]]\nname = 'two'\n"`**

**复杂 = toml.解析(复杂文本)**

**写出 = toml.格式化(复杂.value)**

**往返 = toml.解析(写出.value)**

**重复键 = toml.解析("a = 1\na = 2\n")**

**重复表 = toml.解析("[a]\nx = 1\n[a]\ny = 2\n")**

**坏语法 = toml.解析("a = [1, 2\n")**

**非有限 = toml.解析("x = inf\n")**

**写空值 = toml.格式化({a: None})**

`return {基础名: 基础.value.name, 基础数: 基础.value.count, 基础版: 基础.value.pkg.ver, 内联真: 复杂.value.app.inline.ok, 内联数: 复杂.value.app.inline.n, 日期: 复杂.value.app.released, 时间戳: 复杂.value.app.ts, 工人数: 长度(复杂.value.workers), 首工人: 复杂.value.workers[0].name, 次工人: 复杂.value.workers[1].name, 往返一致: 往返.value == 复杂.value, 重复键码: 重复键.code, 重复表码: 重复表.code, 坏语法码: 坏语法.code, 非有限码: 非有限.code, 写空码: 写空值.code}`
