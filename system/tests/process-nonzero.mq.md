---
import:
  process: "std:process"
---

# @exec process

## main

**结果 = process.运行("/bin/sh", ["-c", "printf err >&2; exit 7"])**

`return [结果.ok, 结果.value.exit_code, 结果.value.termination, 结果.value.timed_out, 结果.value.signal, 结果.value.stdout, 结果.value.stderr]`
