---
import:
  p: "std:path"
---

# @exec path_ops

## main

**拼相对 = p.拼接("dir/sub", "../f.txt")**

**拼绝对覆盖 = p.拼接("dir/sub", "/etc/hosts")**

**相对1 = p.相对路径("/a/b/c", "/a/d/e.txt")**

**相同 = p.相对路径("a/b", "a/./b")**

**相对混用 = p.相对路径("/a/b", "a/b")**

**相对坏基 = p.相对路径("../a", "b")**

**主名1 = p.主文件名("dir/archive.tar.gz")**

**主名隐 = p.主文件名("dir/.gitignore")**

**换扩1 = p.替换扩展名("dir/a.txt", "md")**

**换扩带点 = p.替换扩展名("/a/b.txt", ".json")**

**去扩 = p.替换扩展名("dir/a.txt", "")**

**换扩隐藏 = p.替换扩展名("dir/.env", "bak")**

**换扩无名 = p.替换扩展名("dir/", "txt")**

`return {拼相对: 拼相对, 拼绝对覆盖: 拼绝对覆盖, 相对1: 相对1.value, 相同: 相同.value, 相对混用码: 相对混用.code, 相对坏基码: 相对坏基.code, 主名1: 主名1, 主名隐: 主名隐, 换扩1: 换扩1.value, 换扩带点: 换扩带点.value, 去扩: 去扩.value, 换扩隐藏: 换扩隐藏.value, 换扩无名码: 换扩无名.code}`
