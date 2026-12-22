---
import:
  table_lib: "std:collections/table"
---

# @exec table_access

## main

`数据 = 表(["学号", "姓名", "成绩"], [["001", "张三", 95], ["002", "李四", 87]])`

`首条 = table_lib.记录(数据, 0)`

`全部 = table_lib.记录集(数据)`

`成绩列 = table_lib.取列(数据, "成绩")`

`单值 = table_lib.取值(数据, 1, "姓名")`

`重表 = 表(["名", "名"], [["a", "b"]])`

`重列错 = table_lib.记录(重表, 0)`

`缺列错 = table_lib.取列(数据, "不存在")`

`越界错 = table_lib.记录(数据, 5)`

`负行错 = table_lib.取值(数据, -1, "姓名")`

`非表错 = table_lib.记录集([1, 2])`

`return {首条: 首条.value, 行数: 长度(全部.value), 成绩列: 成绩列.value, 单值: 单值.value, 重列码: 重列错.code, 缺列码: 缺列错.code, 越界码: 越界错.code, 负行码: 负行错.code, 非表码: 非表错.code}`
