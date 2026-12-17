---
import:
  fs_lib: "std:fs/file"
---

# @exec fs_binary

## main

**建目录 = fs_lib.创建目录("out-bin")**

**原始 = [0, 255, 128]**

**写原始 = fs_lib.写字节("out-bin/raw.bin", 原始)**

**读回 = fs_lib.读字节("out-bin/raw.bin")**

**文本读失败 = fs_lib.读文本("out-bin/raw.bin")**

**块0 = fs_lib.读字节块("out-bin/raw.bin", 0, 1)**

**块1 = fs_lib.读字节块("out-bin/raw.bin", 1, 1)**

**块2 = fs_lib.读字节块("out-bin/raw.bin", 2, 2)**

**重组 = list.concat(list.concat(块0.value.bytes, 块1.value.bytes), 块2.value.bytes)**

**越界 = fs_lib.读字节块("out-bin/raw.bin", 4, 1)**

**负偏移 = fs_lib.读字节块("out-bin/raw.bin", -1, 1)**

**非法字节 = fs_lib.写字节("out-bin/raw.bin", [0, 256])**

**未损 = fs_lib.读字节("out-bin/raw.bin")**

**首创 = fs_lib.条件写文本("out-bin/note.txt", "old", None)**

**重复创建 = fs_lib.条件写文本("out-bin/note.txt", "overwrite", None)**

**无变更 = fs_lib.条件写文本("out-bin/note.txt", "old", "old")**

**冲突 = fs_lib.条件写文本("out-bin/note.txt", "new", "wrong")**

**仍旧 = fs_lib.读文本("out-bin/note.txt")**

**更新 = fs_lib.条件写文本("out-bin/note.txt", "new", "old")**

**最新 = fs_lib.读文本("out-bin/note.txt")**

**删1 = fs_lib.删除("out-bin/raw.bin")**

**删2 = fs_lib.删除("out-bin/note.txt")**

**删目录 = fs_lib.删除("out-bin")**

`return {建目录: 建目录.ok, 写长: 写原始.value.count, 读回: 读回.value, 文本失败码: 文本读失败.code, 块1: 块1.value, 块2: 块2.value, 重组一致: 重组 == 原始, 越界码: 越界.code, 负偏移码: 负偏移.code, 非法字节码: 非法字节.code, 原文件未损: 未损.value == 原始, 首创: 首创.value, 重复创建码: 重复创建.code, 无变更: 无变更.value, 冲突码: 冲突.code, 冲突后仍旧: 仍旧.value, 更新: 更新.value, 最新: 最新.value, 清理: [删1.ok, 删2.ok, 删目录.ok]}`
