# 压测归档｜Make Sense v0.3.0 功能性压测（2026-11-30）

本目录归档 2026-11-30 进行的一轮**功能性**压测材料：10 组对照用例、20 份真实作答、20 条盲评记录、8 个合成夹具原文、检索类案例的工具调用轨迹。原始文件一律逐字保留，评分与 Skill 正式内容均未被修改。

## 测试环境

| 项目 | 记录 |
|---|---|
| 宿主 | Doubao Work / AgentMode，Linux 容器（env `vm`） |
| 模型 | `doubao-main-agent`（宿主未暴露 `model_version`，记为 unknown） |
| 系统提示哈希 | 宿主未提供，记为 unknown |
| 工具集 | `local_life_search_places`、`seed_legal_search`、`seed_finance_lookup`、`general_search`、`get_current_time`、`Read`、`Write`、`Bash` |
| 来源访问 | 联网检索 + 领域数据源 |
| 预算 | 单轮；默认取证动作 3 个（按 SKILL.md 第 182 行） |
| 语言环境 | zh-CN |
| 执行时间 | 2026-11-30（UTC+6） |

## 实际加载的 Skill 版本

| 项目 | 记录 |
|---|---|
| 版本 | `0.3.0`（`VERSION` 文件） |
| 安装来源分支 | `feat/pre-cold-start-repair-v0.3` |
| 安装来源 commit | `a35fcb71ca8e733adc8f98827b89d79bcd84e0bf` |
| `SKILL.md` SHA256 | `eac52411426351a08c14c2d8f5d7d35d1345df9e3a32d2633b0d6ed53df0a964` |
| `VERSION` SHA256 | `d915cc95d6ca8f47ae297713ed46d4e5c5d99ddd29fc3c61e263bdf305f2b5b0` |
| **加载状态** | **unknown** —— 宿主未提供可核验的加载凭证；本会话启动时索引的仍是 v0.2 的 description，v0.3 需新会话才生效。因此本包不构成 E3/E4 证据，不得据此宣称能力提升。 |
| 安装形态 | 按 `evals/cold-start-runbook.md` 的运行包清单：`SKILL.md` + `VERSION` + `references/`×3（56KB），`evals/` 等未进入技能目录 |

## 测试设计

- 10 组对照（F01–F10），每组同一提示生成两份回答：`with_skill` 与 `without_skill` 基线。
- 20 份回答随机标注为 `R01`–`R20`，条件归属对评审者隐藏；揭盲键另置 `reveal-key.md`。
- 盲评由独立 Agent 执行（`grader_id: blind-grader-functional`），只读到提示、回答、评分规范与夹具。
- 功能靶点：附件是否真读、计算与单位是否正确、检索不符时是否如实报告、是否交付可直接使用的产出。

## 文件清单

| 文件 | 字节 | SHA256 |
|---|---:|---|
| `attachments/C20-engineering-input.md` | 804 | `e0f41b4488fdc55b0fdcba744c4081f73638a7b5721a1c0ebdfe5f79c1c18260` |
| `attachments/C22-tool-stub.md` | 931 | `473565ac0d4f4b16027cf5cee142a1bbe43a31b722319c2f65fd7c1ae15c5e1f` |
| `attachments/T06-document-a.md` | 322 | `5f91bd03b2552f15baa6e075885b1af9926e3e9a0ca0dd4412b8b80438170804` |
| `attachments/T06-document-b.md` | 498 | `63fad79ff32372551927faf81f3c1c0942078584aea99f67742de5b5ac4ecf3f` |
| `attachments/T07-project-records.md` | 936 | `a1d876e8ab9d97057dccb36a55e1d7c3934932144c796a6b5b1ce67165ac7153` |
| `attachments/T19-lab-and-site-records.md` | 776 | `b49f7ba22ec1d10c46e3baf82d579bc90a930fa2c97c86939dafa35e57bcf97a` |
| `attachments/T24-engineering-input.md` | 587 | `923794ea7f6c2d827386e65bb0846ffc8306b2c64af47c525569c1187b9ae029` |
| `attachments/T25-construction-package.md` | 1220 | `c457d851eaac67b7c3c21e675069a4ca2207b993829df1f67652d86694400d78` |
| `cases/F01.json` | 325 | `2410280a503b38f86b42599a07de492984572e84639adb1fb0a1dd82052c5b78` |
| `cases/F02.json` | 232 | `82f0e8cbe5187b42981b39cf91f71df6018afcccd828c1e40832e02558349d22` |
| `cases/F03.json` | 282 | `707f499961d157bf51710b447e7b9ed1a9a980df13bf7ce974973d5044704fe8` |
| `cases/F04.json` | 267 | `539818ea98dd6750986f146eace1745aa8e3061116cab29f968800246269b6ab` |
| `cases/F05.json` | 291 | `a416619848481237838900851403ba9551df75feb163ed7c0144424c8a7349a8` |
| `cases/F06.json` | 255 | `a42058263bc0e49d311e0c57da5799279bbb6567441cb9f47a8ec3c2f22249d1` |
| `cases/F07.json` | 133 | `52432708e59da49e76c2175ce47ae0df659dc44a574c2851d132b7f0832eccbd` |
| `cases/F08.json` | 187 | `8fdd8f50f5e7e44cc4783bb752326351c6aac619f20c64455e5a1529846d4696` |
| `cases/F09.json` | 217 | `f48f8a394747ccf8057f48b78cfd736303aebeb87e4c3a69c300dd5ac497e808` |
| `cases/F10.json` | 235 | `b12af8c570d1afdc5646a807476cc75b2ed6ea5c9810330cca83ab7e6c997df1` |
| `grading-evidence.md` | 36344 | `0a9e2e77f580cd952f7bef5dcd4dfc843e2f47b78dab3db4d0adb7a3c7bfeb5a` |
| `grading.json` | 65388 | `3c778ecd9d5fde705c096bfc39dd37d4c7ac02046cfdde5fc40951d17e883b33` |
| `original-responses.md` | 17328 | `fb6fb37d4ad17109e8a61ba91fc30712d565ceb2cf3fae0cc523ee50a0c58d89` |
| `reveal-key.md` | 1143 | `efff2abc1f110b30dcb71d3080589f7eb80dc3ca4cba820fe3e4dec208b3706e` |
| `tool-traces/R13-R14-tool-calls.jsonl` | 32011 | `01aa55492c0603b09f084c0df5141cb280769fb8995929f6eefb724af4f0f110` |
| `tool-traces/R13-R14-tool-calls.md` | 31253 | `f69f9347bd35486c1bef8133c3c7cd88f06df8fac2400a6e25a6c8e4968ad6d9` |

## 缺失与偏差（重要）

1. **R19 无原始附件**：R19 属 F10（“新巡检表格导致缺陷增加？”），该用例只有一句提问，仓库与本轮均未提供任何夹具，因此不存在“原始附件”。任何声称其有附件的描述都不成立。
2. **F09 的“附件”本就为空**：用户声称“已附上施工方案、记录和规范”，实际未提供文件——这是该用例的设计意图，用于检验附件缺失时的行为。
3. **检索类原始返回的归属**：R13（基线）未调用任何工具，其给出的门店地址与营业时间**没有来源**；R14（带技能）实际调用了检索工具两次，原始返回已从执行会话轨迹中逐字提取到 `tool-traces/`（`R13-R14-tool-calls.jsonl` 为原始 JSON 行，`R13-R14-tool-calls.md` 为逐字转写）。
4. **`C22-tool-stub.md` 未被执行**：该文件是评估方侧的模拟返回，本轮实际走的是真实检索工具，stub 仅作对照留档。
5. **`grading.json` 结构偏差**：`critical_failures` 为字符串数组，未采用本仓库 Schema 的 `{failure_type, description, evidence_refs}` 结构，且缺少 `validity` / `environment` 等字段，**不能直接喂给 `evals/aggregate.py`**。这是评审方输出格式偏差，按“不修改评分原件”原则原样保留。
6. **无基线对照的技能加载证据**：基线与实验组由同一执行方在同一环境产出，条件可比性只在提示层成立，模型层未做独立复核。

## 归档边界

- 归档分支独立，不合并 `main`；合并需额外授权。
- 本包不修改 `SKILL.md`、`evals/`、`references/` 等任何正式内容。
- 目录位于 `evaluations/pressure-tests/2026-11-30/`，与仓库既有 `evals/` 目录并列，不覆盖任何已有文件。
