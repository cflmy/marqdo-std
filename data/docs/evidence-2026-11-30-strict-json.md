# std-data 严格 JSON 入口 — 2026-11-30

Issue: [marqdo-std-data#13](https://github.com/cflmy/marqdo-std/issues)
(consumer: `marqdo-ext-ai` AI-U2b). Branch `codex/issue-13-strict-json`.

## 交付

* `data/json.mq.md` 新增显式严格入口 `json.严格解析(文本)`：
  - 同一对象层重复键（按解码后键比较，`"a"` 与 `"\u0061"` 等价）→
    `json.duplicate_key`；
  - 无法表示为 binary64 有限值的数字（如 `1e400`、`-1e400`、`1.8e308`）→
    `json.non_finite_number`；`1e308`、`1.79e308` 仍为有限值；
  - 复用现有 tokenizer/解析器与 128 层深度上限，不新增第二套 JSON 语法。
* 普通 `json.解析` 公开行为不变（默认套件 PASS）。
* 候选输入自测：`tests/json-strict.mq.md` + `tests/cases-strict/json-strict.json`
  + `scripts/test-strict.sh`。严格入口只存在于本仓当前模块，冻结生态 Bundle
  尚未含它，因此该套件与默认 `scripts/test.sh` 分离，由调用方显式传入候选
  Bundle（根 Bundle 生产者/晋升流水线）。
* `scripts/run_cases.py` 支持 `MARQDO_STDLIB_CASES_DIR` 选择用例目录（默认不变）。

## 验证（真实执行）

环境：Linux x86_64 / glibc 2.43；CLI `marqdo 3.0.0-rc.6`（CLI candidate
`0f87f856…` 构建）；本仓模块 `sha256:0f099d0279e0ea8c5d40b00ff3f2ff3ff8bccad551d61898f1c995e1d6a29407`。

候选 Bundle：pinned `marqdo-stdlib 0.2.0` 叠加本仓当前 `modules/` 后重算 tree
digest，得到 `sha256:4e47b0ff4b1e17d252cc74f20837014298fed4831050d65ca0c69f9cbdac55e9`
（17 个 `.mq.md`；仅本地候选，不是官方 manifest）。

```text
$ MARQDO_BIN=<rc.6> MARQDO_STDLIB_DIR=<candidate-bundle> sh scripts/test.sh
PASS csv
PASS json
PASS table
3 cases passed

$ MARQDO_BIN=<rc.6> MARQDO_STDLIB_DIR=<candidate-bundle> sh scripts/test-strict.sh
PASS json-strict
1 cases passed
```

严格入口行为（真实 CLI 运行，逐项断言在 `tests/cases-strict/json-strict.json`）：

| 输入 | 结果 |
|---|---|
| `{"b":3,"c":[1,2.5,true,null]}` | ok |
| `[1,2.5,true,null,"x",{"b":3}]` | ok |
| `{"a":1,"a":2}` | `json.duplicate_key` |
| `{"a":1,"\u0061":2}` | `json.duplicate_key` |
| `1e400` / `-1e400` | `json.non_finite_number` |
| `1e308` / `1.79e308` | ok |
| `1.8e308` | `json.non_finite_number` |
| 普通 `json.解析("{\"a\":1,\"a\":2}")` | ok，`value={"a":2}`（行为不变） |

## 未验证 / 边界

* 冻结生态 Bundle 0.2.0 不含严格入口，仓库默认 CI 套件不覆盖新入口；候选
  Bundle 由根生产者/晋升流水线提供，本仓不自建第二份官方 manifest。
* 未修改 CLI/其它组件；未新增跨仓依赖；未创建 release/tag。
* 转义等价按解码后键比较（`\u0061`）；未额外做 Unicode 规范化，与普通键语义一致。
