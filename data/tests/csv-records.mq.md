---
import:
  csv: "std:data/csv"
---

# @exec csv_records

## main

**`空 = csv.解析记录("")`**

**`基本 = csv.解析记录("name,note\nalice,\"hi, there\"\nbob,ok\n")`**

**`换行 = csv.解析记录("name,note\nalice,\"line1\nline2\"\n")`**

**`写出 = csv.格式化记录(基本.value.headers, 基本.value.records)`**

**`往返 = csv.解析记录(写出.value)`**

**`重复列 = csv.解析记录("name,name\nalice,bob\n")`**

**`缺列严格 = csv.解析记录("name,score\nalice\n")`**

**`缺列宽松 = csv.解析记录("name,score\nalice\nbob,10,extra\n", {strict: false})`**

**`坏引号 = csv.解析记录("name,note\nalice,\"unterminated")`**

**`非法引号 = csv.解析记录("name,note\nalice,a\"b\n")`**

`return {空: 空.value, 表头: 基本.value.headers, 首行: 基本.value.records[0], 行数: 长度(基本.value.records), 换行值: 换行.value.records[0].note, 往返一致: 往返.value.records == 基本.value.records, 重复列码: 重复列.code, 缺列码: 缺列严格.code, 缺列原始行: 缺列严格.raw_row, 宽松结果: 缺列宽松.value.records, 坏引号码: 坏引号.code, 非法引号码: 非法引号.code}`
