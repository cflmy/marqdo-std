# @exec core

## 成功

`params(值)`

构造标准成功结果。

`return {ok: true, value: 值}`

## 失败

`params(代码, 消息)`

构造标准可恢复失败结果。

`if 类型(代码) != "Text" or 代码 == ""`

`return {ok: false, code: "core.invalid_error_code", message: "错误码必须是非空文本"}`

`end`
`if 类型(消息) != "Text"`

`return {ok: false, code: "core.invalid_error_message", message: "错误消息必须是文本"}`

`end`
`return {ok: false, code: 代码, message: 消息}`

## 是数字

`params(值)`

**类 = 类型(值)**

`return 类 == "Int" or 类 == "Float"`

## 校验结果

`params(结果)`

校验一个值是否符合 Marqdo 标准 Result 结构（成功含 value，失败含非空文本 code 与文本 message）。

`if 类型(结果) != "Map" or not map.has(结果, "ok") or 类型(map.get(结果, "ok")) != "Bool"`

`return 失败("core.invalid_result", "Result 必须是包含 Bool 字段 ok 的 Map")`

`end`
`if map.get(结果, "ok")`

`if not map.has(结果, "value")`

`return 失败("core.invalid_result", "成功 Result 必须包含 value 字段")`

`end`
`return 成功(结果)`

`end`
`if not map.has(结果, "code") or 类型(map.get(结果, "code")) != "Text" or map.get(结果, "code") == ""`

`return 失败("core.invalid_result", "失败 Result 必须包含非空文本 code 字段")`

`end`
`if not map.has(结果, "message") or 类型(map.get(结果, "message")) != "Text"`

`return 失败("core.invalid_result", "失败 Result 必须包含文本 message 字段")`

`end`
`return 成功(结果)`

## 是成功

`params(结果)`

`return 类型(结果) == "Map" and map.has(结果, "ok") and map.get(结果, "ok") == true and map.has(结果, "value")`

## 是失败

`params(结果)`

`return 类型(结果) == "Map" and map.has(结果, "ok") and map.get(结果, "ok") == false and map.has(结果, "code")`

## 取或默认

`params(结果, 默认值)`

若为合法成功结果则返回 value，否则返回调用者显式提供的 默认值。

`if 是成功(结果)`

`return map.get(结果, "value")`

`end`
`return 默认值`

## 收集全部

`params(结果列表)`

将 Result 列表收集为单值结果列表；遇到首个失败或非法 Result 立即返回失败。

`if 类型(结果列表) != "List"`

`return 失败("core.invalid_list", "结果列表必须是 List")`

`end`
**值表 = []**

**i = 0**

`while i < 长度(结果列表)`

**项 = 结果列表[i]**

**校 = 校验结果(项)**

`if not 校.ok`

`return 校`

`end`
`if not map.get(项, "ok")`

`return 项`

`end`
**值表 = list.append(值表, map.get(项, "value"))**

**i = i + 1**

`end`
`return 成功(值表)`

## 绝对值

`params(值)`

`if not 是数字(值)`

`return 失败("core.invalid_number", "绝对值参数必须是整数或小数")`

`end`
`if 值 < 0`

`return 成功(0 - 值)`

`end`
`return 成功(值)`

## 符号

`params(值)`

`if not 是数字(值)`

`return 失败("core.invalid_number", "符号参数必须是整数或小数")`

`end`
`if 值 < 0`

`return 成功(-1)`

`end`
`if 值 > 0`

`return 成功(1)`

`end`
`return 成功(0)`

## 最小值

`params(甲, 乙)`

`if not 是数字(甲) or not 是数字(乙)`

`return 失败("core.invalid_number", "最小值参数必须是整数或小数")`

`end`
`if 甲 <= 乙`

`return 成功(甲)`

`end`
`return 成功(乙)`

## 最大值

`params(甲, 乙)`

`if not 是数字(甲) or not 是数字(乙)`

`return 失败("core.invalid_number", "最大值参数必须是整数或小数")`

`end`
`if 甲 >= 乙`

`return 成功(甲)`

`end`
`return 成功(乙)`

## 夹紧

`params(值, 下界, 上界)`

`if not 是数字(值) or not 是数字(下界) or not 是数字(上界)`

`return 失败("core.invalid_number", "夹紧参数必须是整数或小数")`

`end`
`if 下界 > 上界`

`return 失败("core.invalid_range", "夹紧下界不能大于上界")`

`end`
`if 值 < 下界`

`return 成功(下界)`

`end`
`if 值 > 上界`

`return 成功(上界)`

`end`
`return 成功(值)`

## 安全除法

`params(被除数, 除数)`

`if not 是数字(被除数) or not 是数字(除数)`

`return 失败("core.invalid_number", "安全除法参数必须是整数或小数")`

`end`
`if 除数 == 0`

`return 失败("core.division_by_zero", "除数不能为零")`

`end`
`return 成功(被除数 / 除数)`

## 安全取模

`params(被除数, 除数)`

`if 类型(被除数) != "Int" or 类型(除数) != "Int"`

`return 失败("core.invalid_integer", "安全取模参数必须是整数")`

`end`
`if 除数 == 0`

`return 失败("core.division_by_zero", "取模除数不能为零")`

`end`
`return 成功(被除数 % 除数)`

## 整数幂

`params(底数, 指数)`

`if 类型(底数) != "Int" or 类型(指数) != "Int"`

`return 失败("core.invalid_integer", "整数幂参数必须是整数")`

`end`
`if 指数 < 0`

`return 失败("core.negative_exponent", "整数幂指数不能为负数")`

`end`
**结果 = 1**

**基 = 底数**

**余 = 指数**

`while 余 > 0`

`if 余 % 2 == 1`

**结果 = 结果 * 基**

`end`
**余 = 余 // 2**

`if 余 > 0`

**基 = 基 * 基**

`end`
`end`
`return 成功(结果)`

## 最大公约数

`params(甲, 乙)`

`if 类型(甲) != "Int" or 类型(乙) != "Int"`

`return 失败("core.invalid_integer", "最大公约数参数必须是整数")`

`end`
**a = 甲**

`if a < 0`

**a = 0 - a**

`end`
**b = 乙**

`if b < 0`

**b = 0 - b**

`end`
`while b != 0`

**t = a % b**

**a = b**

**b = t**

`end`
`return 成功(a)`

## 最小公倍数

`params(甲, 乙)`

`if 类型(甲) != "Int" or 类型(乙) != "Int"`

`return 失败("core.invalid_integer", "最小公倍数参数必须是整数")`

`end`
`if 甲 == 0 or 乙 == 0`

`return 成功(0)`

`end`
**约 = 最大公约数(甲, 乙)**

**积 = 甲 // 约.value * 乙**

`if 积 < 0`

**积 = 0 - 积**

`end`
`return 成功(积)`
