---
import:
  process: "std:process"
---

# @exec process

## main

**输出 = process.运行("/bin/sh", ["-c", "printf '%2000s' x"], {"output_limit": 1024})**

**错误 = process.运行("/bin/sh", ["-c", "printf '%2000s' x >&2"], {"output_limit": 1024})**

`return [输出.ok, 输出.value.exit_code, 输出.value.termination, 输出.value.timed_out, 输出.value.stdout_truncated, 输出.value.stderr_truncated, 长度(输出.value.stdout), 长度(输出.value.stderr), 错误.ok, 错误.value.exit_code, 错误.value.termination, 错误.value.stdout_truncated, 错误.value.stderr_truncated, 长度(错误.value.stdout), 长度(错误.value.stderr)]`
