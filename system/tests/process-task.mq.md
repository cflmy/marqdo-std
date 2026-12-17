---
import:
  process: "std:process"
---

# @exec process

## main

**启动 = process.启动("/bin/sh", ["-c", "printf task; exit 6"])**

**等待 = process.等待(启动.value)**

**关闭 = process.关闭(启动.value)**

`return [启动.ok, 等待.ok, 等待.value.exit_code, 等待.value.stdout, 关闭.ok]`
