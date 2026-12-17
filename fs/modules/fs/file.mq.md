---
import:
  utf8: "../text/utf8.mq.md"
---

# @exec file

## 读文本

`params(路径)`

以 UTF-8 读取一个有界的项目文件。文件在打开时整文件载入，上限 8 MiB；
结果使用可恢复 Result 形状。

**流 = resource.open("file", 路径, ["read"])**

**内存 = memory.new(128, 128)**

**读取 = resource.read(流, 内存, 0, 8388608)**

**关闭 = resource.close(流)**

`if not 读取.ok`

`return 读取`

`else`
`if not 关闭.ok`

`return 关闭`

`else`
`if true`

**文本 = utf8.解码(内存, 0, 读取.value.count)**

`if not 文本.ok`

`return 文本`

`else`
`if true`

`return {ok: true, value: 文本.value}`

`end`
`end`
`end`
`end`
`end`
## 写文本

`params(路径, 文本)`

把文本按 UTF-8 写入项目文件。路径必须已经通过 fs_write 授权；
文件只在 resource.close 成功时创建或覆盖，写入缓冲上限 8 MiB。

**内存 = memory.new(128, 128)**

**长度 = utf8.编码(文本, 内存, 0)**

**流 = resource.open("file", 路径, ["write"])**

**写入 = resource.write(流, 内存, 0, 长度)**

**关闭 = resource.close(流)**

`if not 写入.ok`

`return 写入`

`else`
`if not 关闭.ok`

`return 关闭`

`else`
`if true`

`return {ok: true, value: {count: 写入.value.count}}`

`end`
`end`
`end`
## 复制文件

`params(源, 目标)`

按字节复制一个有界的项目文件。源读取和目标写入分别需要
fs_read/fs_write 授权，结果值与 [写文本](#写文本) 相同。

**输入 = resource.open("file", 源, ["read"])**

**内存 = memory.new(128, 128)**

**读取 = resource.read(输入, 内存, 0, 8388608)**

**关闭输入 = resource.close(输入)**

`if not 读取.ok`

`return 读取`

`else`
`if not 关闭输入.ok`

`return 关闭输入`

`else`
`if true`

**输出 = resource.open("file", 目标, ["write"])**

**写入 = resource.write(输出, 内存, 0, 读取.value.count)**

**关闭输出 = resource.close(输出)**

`if not 写入.ok`

`return 写入`

`else`
`if not 关闭输出.ok`

`return 关闭输出`

`else`
`if true`

`return {ok: true, value: {count: 写入.value.count}}`

`end`
`end`
`end`
`end`
`end`
`end`
## 存在

`params(路径)`

`return resource.request("fs.exists", [路径])`

## 元数据

`params(路径)`

`return resource.request("fs.metadata", [路径])`

## 是文件

`params(路径)`

**元数据 = resource.request("fs.metadata", [路径])**

`if not 元数据.ok`

`return 元数据`

`else`
`if true`

`return {ok: true, value: 元数据.value.kind == "file"}`

`end`
`end`
## 是目录

`params(路径)`

**元数据 = resource.request("fs.metadata", [路径])**

`if not 元数据.ok`

`return 元数据`

`else`
`if true`

`return {ok: true, value: 元数据.value.kind == "directory"}`

`end`
`end`
## 列出目录

`params(路径)`

`return resource.request("fs.list", [路径])`

## 创建目录

`params(路径)`

`return resource.request("fs.mkdir", [路径])`

## 删除

`params(路径)`

删除一个文件或空目录。非空目录返回 fs.not_empty，不递归删除。

`return resource.request("fs.remove", [路径])`

## 重命名

`params(源, 目标)`

目标已存在时返回 fs.exists，不覆盖。

`return resource.request("fs.rename", [源, 目标])`

## 追加文本

`params(路径, 文本)`

把文本追加到项目文件；文件不存在时创建。仍受 8 MiB 单次读取上限和
fs_write 授权约束。

`return resource.request("fs.append", [路径, 文本])`

## 读取片段

`params(路径, 偏移, 长度)`

从偏移处读取最多 长度 字节，按 UTF-8 解码后返回文本。偏移/长度必须
是非负整数，长度上限 8 MiB。

`return resource.request("fs.read_at", [路径, 偏移, 长度])`

## 遍历

`params(路径)`

递归列出目录下的普通文件，返回相对项目根的路径列表。跳过符号链接，
深度上限 64，条目上限 4096。

`return resource.request("fs.walk", [路径])`

## 校验字节列表

`params(字节列表)`

校验参数为长度不超过 8 MiB、元素均在 0..=255 范围内的整数列表。

`if 类型(字节列表) != "List"`

`return {ok: false, code: "fs.invalid_bytes", message: "字节内容必须是整数列表（每个元素 0..=255）"}`

`end`
**总长 = 长度(字节列表)**

`if 总长 > 8388608`

`return {ok: false, code: "fs.too_large", message: "字节长度超过 8 MiB 上限", size: 总长}`

`end`
**下标 = 0**

`while 下标 < 总长`

**字节 = 字节列表[下标]**

`if 类型(字节) != "Int" or 字节 < 0 or 字节 > 255`

`return {ok: false, code: "fs.invalid_byte", message: "第 " + 文本(下标) + " 项不是合法字节（0..=255）", index: 下标}`

`end`
**下标 = 下标 + 1**

`end`
`return {ok: true, value: 总长}`

## 所需页数

`params(字节数)`

`if 字节数 <= 0`

`return 1`

`end`
**页数 = (字节数 + 65535) // 65536**

`if 页数 > 128`

`return 128`

`end`
`return 页数`

## 读取全部内存

`params(路径)`

按 64 KiB 页按需增长读取项目文件到 Memory，上限 8 MiB（128 页）。

**流 = resource.open("file", 路径, ["read"])**

**内存 = memory.new(1, 128)**

**已读 = 0**

**结束 = false**

**错误 = None**

`while not 结束 and 错误 == None`

**容量 = memory.size(内存) * 65536**

`if 已读 >= 容量`

`if memory.size(内存) >= 128`

**错误 = {ok: false, code: "fs.too_large", message: "文件大小超过 8 MiB 上限"}**

`else`
`if true`

**旧页 = memory.grow(内存, 1)**

`end`
`end`
`end`
`if 错误 == None`

**本次 = resource.read(流, 内存, 已读, memory.size(内存) * 65536 - 已读)**

`if not 本次.ok`

**错误 = 本次**

`else`
`if true`

**已读 = 已读 + 本次.value.count**

`if 本次.value.eof or 本次.value.count == 0`

**结束 = true**

`end`
`end`
`end`
`end`
`end`
**关闭 = resource.close(流)**

`if 错误 != None`

`return 错误`

`end`
`if not 关闭.ok`

`return 关闭`

`end`
`return {ok: true, value: {memory: 内存, count: 已读}}`

## 读字节

`params(路径)`

无损读取项目文件的原始字节，返回 {ok: true, value: List<Int>}（每个元素 0..=255）。
上限 8 MiB，需要 fs_read 授权；不做 UTF-8 解码。

**读取 = 读取全部内存(路径)**

`if not 读取.ok`

`return 读取`

`end`
**内存 = 读取.value.memory**

**总长 = 读取.value.count**

**字节列表 = []**

**下标 = 0**

`while 下标 < 总长`

**字节列表 = list.append(字节列表, 内存[下标])**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: 字节列表}`

## 写字节

`params(路径, 字节列表)`

无损写入原始字节列表（每个元素 0..=255，上限 8 MiB）。先校验全部字节再打开文件，
非法字节不会改动原文件；文件只在 resource.close 成功时创建或覆盖。

**校验 = 校验字节列表(字节列表)**

`if not 校验.ok`

`return 校验`

`end`
**总长 = 校验.value**

**页数 = 所需页数(总长)**

**内存 = memory.new(页数, 页数)**

**下标 = 0**

`while 下标 < 总长`

**`内存[下标] = 字节列表[下标]`**

**下标 = 下标 + 1**

`end`
**流 = resource.open("file", 路径, ["write"])**

**写入 = resource.write(流, 内存, 0, 总长)**

**关闭 = resource.close(流)**

`if not 写入.ok`

`return 写入`

`end`
`if not 关闭.ok`

`return 关闭`

`end`
`return {ok: true, value: {count: 写入.value.count}}`

## 读字节块

`params(路径, 偏移, 字节数)`

按字节偏移读取有界二进制分块，返回 {ok: true, value: {bytes, next_offset, eof, size}}。
负偏移、负长度或超 8 MiB 返回 fs.invalid_range，偏移超出文件长度返回 fs.offset_out_of_bounds。

`if 类型(偏移) != "Int" or 偏移 < 0`

`return {ok: false, code: "fs.invalid_range", message: "偏移必须是非负整数"}`

`end`
`if 类型(字节数) != "Int" or 字节数 < 0 or 字节数 > 8388608`

`return {ok: false, code: "fs.invalid_range", message: "字节数必须在 0..=8388608 范围内"}`

`end`
**读取 = 读取全部内存(路径)**

`if not 读取.ok`

`return 读取`

`end`
**内存 = 读取.value.memory**

**总长 = 读取.value.count**

`if 偏移 > 总长`

`return {ok: false, code: "fs.offset_out_of_bounds", message: "偏移超出文件长度", offset: 偏移, size: 总长}`

`end`
**终点 = 偏移 + 字节数**

`if 终点 > 总长`

**终点 = 总长**

`end`
**分块 = []**

**下标 = 偏移**

`while 下标 < 终点`

**分块 = list.append(分块, 内存[下标])**

**下标 = 下标 + 1**

`end`
`return {ok: true, value: {bytes: 分块, next_offset: 终点, eof: 终点 >= 总长, size: 总长}}`

## 文本转字节列表

`params(内容)`

**估算 = 长度(text.codepoints(内容)) * 4**

**页数 = 所需页数(估算)**

**内存 = memory.new(页数, 页数)**

**总长 = utf8.编码(内容, 内存, 0)**

**字节列表 = []**

**下标 = 0**

`while 下标 < 总长`

**字节列表 = list.append(字节列表, 内存[下标])**

**下标 = 下标 + 1**

`end`
`return 字节列表`

## 条件写字节

`params(路径, 字节列表, 期望字节列表)`

基于当前字节基线执行条件写入：期望字节列表为 None 时仅当文件不存在才写入；
否则要求文件当前字节与期望逐字节一致。冲突返回 fs.conflict 且不改动原文件；
新旧字节相同返回 {ok: true, value: {changed: false, count}}。

**校验 = 校验字节列表(字节列表)**

`if not 校验.ok`

`return 校验`

`end`
`if 期望字节列表 != None`

**期望校验 = 校验字节列表(期望字节列表)**

`if not 期望校验.ok`

`return 期望校验`

`end`
`end`
**存在结果 = 存在(路径)**

`if not 存在结果.ok`

`return 存在结果`

`end`
`if 期望字节列表 == None`

`if 存在结果.value`

`return {ok: false, code: "fs.conflict", message: "目标文件已存在，条件写入已拒绝并保留原文件"}`

`end`
**写入 = 写字节(路径, 字节列表)**

`if not 写入.ok`

`return 写入`

`end`
`return {ok: true, value: {changed: true, count: 写入.value.count}}`

`end`
`if not 存在结果.value`

`return {ok: false, code: "fs.conflict", message: "目标文件不存在，与期望基线不一致，条件写入已拒绝"}`

`end`
**当前 = 读字节(路径)**

`if not 当前.ok`

`return 当前`

`end`
`if 当前.value != 期望字节列表`

`return {ok: false, code: "fs.conflict", message: "文件内容与期望基线不一致，已拒绝写入并保留原文件"}`

`end`
`if 字节列表 == 期望字节列表`

`return {ok: true, value: {changed: false, count: 长度(字节列表)}}`

`end`
**写入 = 写字节(路径, 字节列表)**

`if not 写入.ok`

`return 写入`

`end`
`return {ok: true, value: {changed: true, count: 写入.value.count}}`

## 条件写文本

`params(路径, 内容, 期望内容)`

按 UTF-8 字节基线执行条件文本写入；冲突返回 fs.conflict 且不改动原文件。

`if 类型(内容) != "Text"`

`return {ok: false, code: "fs.invalid_text", message: "写入内容必须是文本"}`

`end`
**目标字节 = 文本转字节列表(内容)**

**期望字节 = None**

`if 期望内容 != None`

`if 类型(期望内容) != "Text"`

`return {ok: false, code: "fs.invalid_text", message: "期望内容必须是文本或 None"}`

`end`
**期望字节 = 文本转字节列表(期望内容)**

`end`
`return 条件写字节(路径, 目标字节, 期望字节)`
