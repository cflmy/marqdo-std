---
import:
  cli: "std:cli"
---

# @exec cli_test

## main

**基本 = cli.解析(["--input", "data.csv", "rest", "--verbose"])**

**等号与短 = cli.解析(["--count=3", "-o", "out.txt", "-ab", "--", "--literal", "-"])**

**显式开关 = cli.解析(["--verbose", "data.csv", "--x", "1"], {flags: ["verbose"]})**

**无位置 = cli.解析(["--x", "1", "--flag"])**

**省略参数 = cli.解析(None)**

**非文本项 = cli.解析(["--x", 1])**

**空选项名 = cli.解析(["--=bad"])**

`return {基本: 基本.value, 等号与短: 等号与短.value, 显式开关: 显式开关.value, 无位置: 无位置.value, 省略码: 省略参数.code, 非文本码: 非文本项.code, 空选项码: 空选项名.code}`
