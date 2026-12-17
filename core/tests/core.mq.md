---
import:
  core: "std:core"
---

# @exec core_test

## main

**r1 = core.成功(42)**

**r2 = core.失败("demo.bad", "示例失败")**

**全成 = core.收集全部([core.成功(1), core.成功(2), core.成功(3)])**

**全败 = core.收集全部([core.成功(1), r2, core.成功(3)])**

**坏结构 = core.校验结果({ok: true})**

**除零 = core.安全除法(10, 0)**

**坏界 = core.夹紧(5, 10, 2)**

**负幂 = core.整数幂(2, -1)**

`return {成判: core.是成功(r1), 败判: core.是失败(r2), 取值: core.取或默认(r1, 0), 默认: core.取或默认(r2, 99), 收集成: 全成.value, 收集败码: 全败.code, 坏结构码: 坏结构.code, 绝对: core.绝对值(-7).value, 符号: core.符号(-3).value, 夹紧: core.夹紧(15, 0, 10).value, 除零码: 除零.code, 坏界码: 坏界.code, 幂: core.整数幂(2, 10).value, 负幂码: 负幂.code, 公约: core.最大公约数(-18, 24).value, 公倍: core.最小公倍数(12, 18).value}`
