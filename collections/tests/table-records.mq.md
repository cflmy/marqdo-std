---
import:
  table_lib: "std:collections/table"
---

# @exec table_records

## main

**文本序 = table_lib.排序列表(["c", "a", "b"])**

**数字序 = table_lib.排序列表([10, 2, 5])**

**混型错 = table_lib.排序列表([1, "a"])**

**记录 = [{name: "bob", score: 2}, {name: "alice", score: 10}, {name: "alice", score: 1}]**

**按名排 = table_lib.按字段排序(记录, "name")**

**按分排 = table_lib.按字段排序(记录, "score")**

**缺字段 = table_lib.按字段排序([{name: "bob"}, {score: 1}], "name")**

**切1 = table_lib.切片(["a", "b", "c", "d"], 1, 3)**

**切尾 = table_lib.切片(["a", "b", "c"], 1)**

**切负 = table_lib.切片(["a", "b"], -1, 1)**

`return {文本序: 文本序.value, 数字序: 数字序.value, 混型码: 混型错.code, 首名: 按名排.value[0].name, 稳定首分: 按名排.value[0].score, 最低分: 按分排.value[0].score, 缺字段码: 缺字段.code, 切1: 切1.value, 切尾: 切尾.value, 切负码: 切负.code}`
