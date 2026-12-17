
# @exec path
## 是否绝对

`params(路径)`

**点 = text.codepoints(路径)**

`if 长度(点) == 0`

`return false`

`else`
`if 点[0] == 47`

`return true`

`end`
`end`
`return false`

## 分割

`params(文本, 分隔码点)`

**点 = text.codepoints(文本)**

**结果 = []**

**当前 = ""**

**下标 = 0**

`while 下标 < 长度(点)`

`if 点[下标] == 分隔码点`

**结果 = list.append(结果, 当前)**

**当前 = ""**

`else`
`if true`

**当前 = 当前 + text.from_codepoint(点[下标])**

`end`
`end`
**下标 = 下标 + 1**

`end`
`return list.append(结果, 当前)`

## 连接

`params(片段列表)`

空片段被跳过，片段之间只插入一个 /。

**结果 = ""**

**下标 = 0**

`while 下标 < 长度(片段列表)`

**片段 = 文本(片段列表[下标])**

`if 片段 != ""`

`if 结果 == ""`

**结果 = 片段**

`else`
`if true`

**结果 = 结果 + "/" + 片段**

`end`
`end`
`else`
`if true`

**忽略 = 0**

`end`
`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 文件名

`params(路径)`

**片段 = 分割(路径, 47)**

`return 片段[长度(片段) - 1]`

## 目录名

`params(路径)`

**片段 = 分割(路径, 47)**

**结果 = []**

**下标 = 0**

`while 下标 < 长度(片段) - 1`

**结果 = list.append(结果, 片段[下标])**

**下标 = 下标 + 1**

`end`
`return 连接(结果)`

## 扩展名

`params(路径)`

**名字 = 文件名(路径)**

**点列表 = 分割(名字, 46)**

`if 长度(点列表) <= 1`

`return ""`

`end`
`return 点列表[长度(点列表) - 1]`

## 去尾

`params(列表)`

**结果 = []**

**下标 = 0**

`while 下标 < 长度(列表) - 1`

**结果 = list.append(结果, 列表[下标])**

**下标 = 下标 + 1**

`end`
`return 结果`

## 规范

`params(路径)`

词法规范化：折叠 .、空片段和重复 /，用 .. 消去前一片段；
绝对路径保留前导 /。不访问文件系统。

**片段 = 分割(路径, 47)**

**绝对 = 是否绝对(路径)**

**栈 = []**

**下标 = 0**

`while 下标 < 长度(片段)`

**段 = 片段[下标]**

`if 段 == "" or 段 == "."`

**忽略 = 0**

`else`
`if 段 == ".."`

`if 长度(栈) > 0 and 栈[长度(栈) - 1] != ".."`

**栈 = 去尾(栈)**

`else`
`if not 绝对`

**栈 = list.append(栈, 段)**

`else`
`if true`

**忽略绝对根 = 0**

`end`
`end`
`end`
`else`
`if true`

**栈 = list.append(栈, 段)**

`end`
`end`
`end`
**下标 = 下标 + 1**

`end`
`if 绝对`

`return "/" + 连接(栈)`

`end`
`return 连接(栈)`

## 规范片段

`params(路径)`

**规范后 = 规范(路径)**

**原段 = 分割(规范后, 47)**

**结果 = []**

**下标 = 0**

`while 下标 < 长度(原段)`

`if 原段[下标] != "" and 原段[下标] != "."`

**结果 = list.append(结果, 原段[下标])**

`end`
**下标 = 下标 + 1**

`end`
`return 结果`

## 拼接

`params(甲, 乙)`

词法拼接两段路径：若 乙 是绝对路径则返回规范化的 乙，否则按 甲/乙 拼接并规范化。

`if 是否绝对(乙)`

`return 规范(乙)`

`end`
`if 甲 == ""`

`return 规范(乙)`

`end`
`if 乙 == ""`

`return 规范(甲)`

`end`
`return 规范(甲 + "/" + 乙)`

## 相对路径

`params(基准, 目标)`

计算从 基准 到 目标 的词法相对路径（不访问文件系统）。
绝对路径与相对路径混用时返回可恢复错误 path.mixed_kind；基准规范后含前导 .. 无法求相对路径时返回 path.unresolvable_base。

**基绝对 = 是否绝对(基准)**

**目绝对 = 是否绝对(目标)**

`if 基绝对 != 目绝对`

`return {ok: false, code: "path.mixed_kind", message: "不能混用绝对路径与相对路径计算相对路径"}`

`end`
**基段 = 规范片段(基准)**

**目段 = 规范片段(目标)**

`if 长度(基段) > 0 and 基段[0] == ".."`

`return {ok: false, code: "path.unresolvable_base", message: "基准路径包含无法消去的上级片段 .."}`

`end`
**公共 = 0**

`while 公共 < 长度(基段) and 公共 < 长度(目段) and 基段[公共] == 目段[公共]`

**公共 = 公共 + 1**

`end`
**结果段 = []**

**回退 = 公共**

`while 回退 < 长度(基段)`

**结果段 = list.append(结果段, "..")**

**回退 = 回退 + 1**

`end`
**前进 = 公共**

`while 前进 < 长度(目段)`

**结果段 = list.append(结果段, 目段[前进])**

**前进 = 前进 + 1**

`end`
`if 长度(结果段) == 0`

`return {ok: true, value: "."}`

`end`
`return {ok: true, value: 连接(结果段)}`

## 主文件名

`params(路径)`

返回去除最后一个扩展名后的文件名；隐藏文件（如 .gitignore）保持原名。

**名字 = 文件名(路径)**

**点表 = 分割(名字, 46)**

`if 长度(点表) <= 1`

`return 名字`

`end`
`if 长度(点表) == 2 and 点表[0] == ""`

`return 名字`

`end`
**结果 = ""**

**下标 = 0**

`while 下标 < 长度(点表) - 1`

`if 下标 > 0`

**结果 = 结果 + "."**

`end`
**结果 = 结果 + 点表[下标]**

**下标 = 下标 + 1**

`end`
`return 结果`

## 替换扩展名

`params(路径, 新扩展名)`

替换路径文件名的扩展名；新扩展名为空串时移除扩展名，带前导 . 会自动去点。
空路径、以 / 结尾或文件名为 . / .. 时返回 path.no_file_name。

**名字 = 文件名(路径)**

`if 名字 == "" or 名字 == "." or 名字 == ".."`

`return {ok: false, code: "path.no_file_name", message: "路径没有可替换扩展名的文件名"}`

`end`
**扩展 = 新扩展名**

**扩点 = text.codepoints(扩展)**

`if 长度(扩点) > 0 and 扩点[0] == 46`

**去点 = ""**

**下标 = 1**

`while 下标 < 长度(扩点)`

**去点 = 去点 + text.from_codepoint(扩点[下标])**

**下标 = 下标 + 1**

`end`
**扩展 = 去点**

`end`
**主名 = 主文件名(路径)**

**新名 = 主名**

`if 扩展 != ""`

**新名 = 主名 + "." + 扩展**

`end`
**目录 = 目录名(路径)**

`if 是否绝对(路径)`

`if 目录 == ""`

`return {ok: true, value: "/" + 新名}`

`end`
`return {ok: true, value: "/" + 目录 + "/" + 新名}`

`end`
`if 目录 == ""`

`return {ok: true, value: 新名}`

`end`
`return {ok: true, value: 目录 + "/" + 新名}`
