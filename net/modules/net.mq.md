# @exec net

受控、有界的 TCP / TLS 字节流薄封装（底层传输与宿主授权仍由 CLI resource.open 权威执行）。

## 成功

`params(值)`

`return {ok: true, value: 值}`

## 失败

`params(代码, 消息)`

`return {ok: false, code: 代码, message: 消息}`

## 校验传输

`params(传输)`

`if 传输 != "tcp" and 传输 != "tls"`

`return 失败("net.invalid_transport", "网络传输协议仅支持 tcp 或 tls")`

`end`
`return 成功(传输)`

## 解析端点

`params(端点)`

严格解析并校验 host:port 端点：拒绝协议前缀、路径、用户信息、空白/控制字符与越界端口。

`if 类型(端点) != "Text" or 端点 == ""`

`return 失败("net.invalid_endpoint", "端点必须是非空 host:port 文本")`

`end`
**点 = text.codepoints(端点)**

**总长 = 长度(点)**

**冒号 = -1**

**i = 0**

`while i < 总长`

**c = 点[i]**

`if c <= 32 or c == 127 or c == 47 or c == 64 or c == 63 or c == 35 or c == 92`

`return 失败("net.invalid_endpoint", "端点包含非法字符、协议前缀或路径片段")`

`end`
`if c == 58`

**冒号 = i**

`end`
**i = i + 1**

`end`
`if 冒号 <= 0 or 冒号 == 总长 - 1`

`return 失败("net.invalid_endpoint", "端点必须是有效的 host:port 格式")`

`end`
**主机 = ""**

**k = 0**

`while k < 冒号`

**主机 = 主机 + text.from_codepoint(点[k])**

**k = k + 1**

`end`
**端口 = 0**

**p = 冒号 + 1**

`while p < 总长`

**c = 点[p]**

`if c < 48 or c > 57`

`return 失败("net.invalid_endpoint", "端点端口必须是十进制整数")`

`end`
**端口 = 端口 * 10 + (c - 48)**

`if 端口 > 65535`

`return 失败("net.invalid_endpoint", "端点端口超出 1..=65535 范围")`

`end`
**p = p + 1**

`end`
`if 端口 < 1`

`return 失败("net.invalid_endpoint", "端点端口超出 1..=65535 范围")`

`end`
`return 成功({host: 主机, port: 端口, endpoint: 端点})`

## 校验字节列表

`params(字节列表)`

`if 类型(字节列表) != "List" or 长度(字节列表) > 8388608`

`return 失败("net.invalid_bytes", "网络载荷必须是上限 8 MiB 的字节列表")`

`end`
**i = 0**

`while i < 长度(字节列表)`

**b = 字节列表[i]**

`if 类型(b) != "Int" or b < 0 or b > 255`

`return 失败("net.invalid_bytes", "网络字节必须是 0..=255 整数")`

`end`
**i = i + 1**

`end`
`return 成功(长度(字节列表))`

## 打开

`params(传输, 端点)`

校验传输与端点后打开受控 TCP/TLS 连接（宿主 --allow-net 权限由 CLI 权威校验）。

**传校 = 校验传输(传输)**

`if not 传校.ok`

`return 传校`

`end`
**端校 = 解析端点(端点)**

`if not 端校.ok`

`return 端校`

`end`
**句柄 = resource.open(传输, 端点, ["read", "write"])**

`return 成功({handle: 句柄, transport: 传输, endpoint: 端点})`

## 写入字节

`params(连接, 字节列表)`

`if 类型(连接) != "Map" or not map.has(连接, "handle")`

`return 失败("net.invalid_connection", "网络连接对象无效")`

`end`
**字校 = 校验字节列表(字节列表)**

`if not 字校.ok`

`return 字校`

`end`
**总长 = 字校.value**

`if 总长 == 0`

`return 成功({count: 0})`

`end`
**页 = (总长 + 65535) // 65536**

**内存 = memory.new(页, 页)**

**i = 0**

`while i < 总长`

**`内存[i] = 字节列表[i]`**

**i = i + 1**

`end`
**写 = resource.write(连接.handle, 内存, 0, 总长)**

`if not 写.ok`

`return 写`

`end`
`return 成功({count: 写.value.count})`

## 追加块

`params(结果, 内存, 起, 止)`

**子 = []**

**i = 起**

`while i < 止`

**子 = list.append(子, 内存[i])**

**i = i + 1**

`end`
`return list.concat(结果, 子)`

## 读取字节

`params(连接, 最大字节 = 65536)`

有界读取网络流直到 EOF；若未到达 EOF 即超出 最大字节 上限，明确返回 net.response_too_large 而不静默截断。

`if 类型(连接) != "Map" or not map.has(连接, "handle")`

`return 失败("net.invalid_connection", "网络连接对象无效")`

`end`
`if 类型(最大字节) != "Int" or 最大字节 < 1 or 最大字节 > 8388608`

`return 失败("net.invalid_limit", "最大读取字节必须是 1..=8388608 整数")`

`end`
**结果 = []**

**已读 = 0**

**结尾 = false**

**超限 = false**

**内存 = memory.new(1, 1)**

`while not 结尾 and not 超限`

**剩余 = 最大字节 - 已读**

**本限 = 8192**

`if 剩余 + 1 < 本限`

**本限 = 剩余 + 1**

`end`
**读 = resource.read(连接.handle, 内存, 0, 本限)**

`if not 读.ok`

`return 读`

`end`
**数量 = 读.value.count**

**结尾 = 读.value.eof**

`if 已读 + 数量 > 最大字节`

**超限 = true**

`else`
`if true`

**偏移 = 0**

`while 偏移 < 数量`

**止 = 偏移 + 128**

`if 止 > 数量`

**止 = 数量**

`end`
**结果 = 追加块(结果, 内存, 偏移, 止)**

**偏移 = 止**

`end`
**已读 = 已读 + 数量**

`if 数量 == 0 and not 结尾`

**结尾 = true**

`end`
`end`
`end`
`end`
`if 超限`

`return 失败("net.response_too_large", "网络响应超过最大读取字节上限")`

`end`
`return 成功({bytes: 结果, count: 已读, eof: true})`

## 关闭

`params(连接)`

`if 类型(连接) != "Map" or not map.has(连接, "handle")`

`return 失败("net.invalid_connection", "网络连接对象无效")`

`end`
`return resource.close(连接.handle)`

## 往返交换

`params(传输, 端点, 请求字节, 最大响应字节 = 65536)`

先完成全部参数与预算预检（任一非法即零网络请求返回失败），再执行一次完整的打开、写入、有界读取与关闭。

**传校 = 校验传输(传输)**

`if not 传校.ok`

`return 传校`

`end`
**端校 = 解析端点(端点)**

`if not 端校.ok`

`return 端校`

`end`
**字校 = 校验字节列表(请求字节)**

`if not 字校.ok`

`return 字校`

`end`
`if 类型(最大响应字节) != "Int" or 最大响应字节 < 1 or 最大响应字节 > 8388608`

`return 失败("net.invalid_limit", "最大响应字节必须是 1..=8388608 整数")`

`end`
**开 = 打开(传输, 端点)**

`if not 开.ok`

`return 开`

`end`
**连接 = 开.value**

**写 = 写入字节(连接, 请求字节)**

`if not 写.ok`

**关 = 关闭(连接)**

`return 写`

`end`
**读 = 读取字节(连接, 最大响应字节)**

**关 = 关闭(连接)**

`if not 读.ok`

`return 读`

`end`
`if not 关.ok`

`return 关`

`end`
`return 成功({bytes: 读.value.bytes, count: 读.value.count})`
