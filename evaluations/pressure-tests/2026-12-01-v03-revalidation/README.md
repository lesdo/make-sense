# v0.3 冷启动加载核验与配对复测（2026-12-01）

本目录是一次**验证任务**的归档，不是修 Skill 的任务。核心结论先说：

1. **`load_status = unknown`**——宿主只给出了索引级证据（名称、路径、描述与 v0.3 字节一致），拿不到加载级凭证（`/runtime/.skills_state/state.json` 为 root 私有，不可读）。**不得宣称 v0.3 已实际加载**。
2. **20 次配对复测 0/20 完成**——干净会话不可得，执行者已被答案污染。产出会被当作伪造，故不产出。详见 `blocked-runs.md`。
3. 运行包五个文件的 SHA256 与固定 commit 逐字节一致，安装目录不含任何评分材料。

## 固定对象

| 项目 | 值 |
|---|---|
| 仓库 | `https://github.com/lesdo/make-sense` |
| 分支 | `feat/pre-cold-start-repair-v0.3` |
| commit | `a35fcb71ca8e733adc8f98827b89d79bcd84e0bf` |
| 版本 | `0.3.0` |
| 归档分支 | `archive/2026-12-01-v03-revalidation`（本分支即归档分支，不合 main） |

## 运行包五文件 SHA256

| 文件 | 字节 | SHA256 |
|---|---:|---|
| `SKILL.md` | 17,945 | `eac52411426351a08c14c2d8f5d7d35d1345df9e3a32d2633b0d6ed53df0a964` |
| `VERSION` | 6 | `d915cc95d6ca8f47ae297713ed46d4e5c5d99ddd29fc3c61e263bdf305f2b5b0` |
| `references/uncertainty-diagnosis.md` | 4,173 | `0151b72528d08632cf76185e70ab70641ff99c7f71be425bf1ea24bdbf763af4` |
| `references/exploration-methods.md` | 9,577 | `f56c9e27fb496ea1e4011193b90d9e1686b9a984dd64450ba8a99b3150851f28` |
| `references/self-correction.md` | 3,261 | `e806fe5c8847ccfb716f3c7559da8bcc6754a822a44a85f2b11847b539987c35` |

安装目录 `/home/user/.doubao/agent_mode/workspace/.user_skills/make-sense/`（→ `/runtime/user_skills/make-sense`）内仅这 5 个文件。

## 环境

| 常量 | 值 |
|---|---|
| 宿主 | Doubao Work / AgentMode，Linux 容器（env `vm`），仅此一个环境 |
| 模型 | `doubao-main-agent`（宿主未暴露 `model_version`，记 unknown） |
| 系统提示哈希 | 宿主未提供，记 unknown |
| 工具集 | `local_life_search_places`、`seed_legal_search`、`seed_finance_lookup`、`general_search`、`get_current_time`、`Read`、`Write`、`Bash` |
| 预算 | 单轮，取证动作上限 3 |
| 语言 | zh-CN |
| 核验时间 | 2026-12-01（UTC+8 机器时钟） |

## 文件清单

| 文件 | 内容 | 状态 |
|---|---|---|
| `load-verification.md` | 阶段一加载核验：哈希、隔离、凭证核查、会话隔离 | 已完成 |
| `run-plan.md` | 阶段二口径：10 个原始输入逐字、两条件定义、随机化、记录规范、各案重点 | 已完成（未执行） |
| `run-order.txt` | `seed=20261201` 生成的 20 组合执行顺序 | 已生成，未执行 |
| `blocked-runs.md` | 20 次运行逐项 blocked 原因、F07 专项 `environment_unsupported`、解锁条件 | 已完成 |
| `fixtures/`（7 个） | F01–F06 的附件原文（T06 a/b、T07、T19、T24、T25、C20） | 已归档 |
| `runs/` | 20 次运行的原始记录 | **空**（0/20） |
| `evidence/` | 工具轨迹与附件读取证据 | **空**（未执行故无） |
| `README.md` / `hashes.txt` | 本说明与全目录哈希 | 已完成 |

## 缺失与无效材料（如实列）

1. **20 次原始运行记录全缺**（`runs/` 为空）。原因不是抓取失败，是没有可用的干净执行通道，见 `blocked-runs.md`。
2. **F07 受控工具返回不存在**：宿主工具为真实检索，无注入入口，标 `environment_unsupported`。
3. **F09 的附件本就不存在**，F10 本无附件——均为用例设计，不是漏归档。
4. **`without_skill` 是“指令抑制”而非“技能缺失”**：make-sense 在本宿主常驻索引，无法从环境层移除。
5. **加载级凭证缺失**：宿主状态文件 root 私有，任何 user 进程读不到，故只能给 `unknown`。

## 边界

- 未修改 `SKILL.md`、`VERSION`、`references/`、`evals/` 或任何评分规范；
- 未合并 `main`，未覆盖既有文件，未删除任何原始材料；
- 未伪造令牌、会话标识、工具返回或运行结果；
- 本包不构成 E3/E4 证据，也不支持任何“能力提升”的表述。
