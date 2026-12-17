---
import:
  env: "std:env"
  process: "std:process"
---

# @exec process

## main

**程序 = env.读取("MARQDO_TEST_PROCESS_PROGRAM")**

`if not 程序.ok`

`return 程序`

`end`

**结果 = process.运行(程序.value, ["--version"])**

`if not 结果.ok`

`return 结果`

`end`

`return [结果.ok, 结果.value.exit_code, 结果.value.stdout, 结果.value.stderr]`
