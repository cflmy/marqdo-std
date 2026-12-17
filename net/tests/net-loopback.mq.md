---
import:
  net: "std:net"
  env_lib: "std:env"
---

# @exec net_loopback_test

## main

**端口 = env_lib.读取("NET_TEST_PORT").value**

**端点 = "127.0.0.1:" + 端口**

**正常 = net.往返交换("tcp", 端点, [80, 73, 78, 71], 64)**

**超限 = net.往返交换("tcp", 端点, [66, 73, 71], 4)**

`return {正常字节: 正常.value.bytes, 正常数: 正常.value.count, 超限码: 超限.code}`
