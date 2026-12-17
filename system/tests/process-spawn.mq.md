---
import:
  process: "std:process"
---

# @exec process

## main

**缺失 = process.运行("/nonexistent/marqdo-probe", [])**

**不可执行 = process.运行("/", [])**

`return [缺失.ok, 缺失.code, 不可执行.ok, 不可执行.code]`
