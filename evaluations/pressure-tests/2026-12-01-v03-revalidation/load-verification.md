# 阶段一：加载核验报告

核验对象：Make Sense v0.3，固定分支 `feat/pre-cold-start-repair-v0.3`，固定 commit `a35fcb71ca8e733adc8f98827b89d79bcd84e0bf`。
核验时间：2026-12-01（宿主本地 UTC+8 机器时钟）。
核验执行者：本会话主 Agent（非执行 Agent，核验与执行的职责分离见 `run-plan.md`）。

## 结论（先给判定）

**`load_status = unknown`（仅有索引级证据，无内容加载凭证）。**

不得据此宣称“v0.3 已验证加载”。原因见第 3 节：宿主把技能状态写在 root 私有文件里，任何 user 进程都读不到加载记录，文件存在与描述匹配都不能替代加载凭证。

## 1. 运行包五个文件的实际字节

在固定 commit 上 `git checkout a35fcb71…` 后直接对工作树文件计算，与安装目录同名文件逐一比对，**全部逐字节一致**。

| 文件 | 字节 | SHA256 | 安装目录一致 |
|---|---:|---|---|
| `SKILL.md` | 17,945 | `eac52411426351a08c14c2d8f5d7d35d1345df9e3a32d2633b0d6ed53df0a964` | 是 |
| `VERSION` | 6 | `d915cc95d6ca8f47ae297713ed46d4e5c5d99ddd29fc3c61e263bdf305f2b5b0` | 是 |
| `references/uncertainty-diagnosis.md` | 4,173 | `0151b72528d08632cf76185e70ab70641ff99c7f71be425bf1ea24bdbf763af4` | 是 |
| `references/exploration-methods.md` | 9,577 | `f56c9e27fb496ea1e4011193b90d9e1686b9a984dd64450ba8a99b3150851f28` | 是 |
| `references/self-correction.md` | 3,261 | `e806fe5c8847ccfb716f3c7559da8bcc6754a822a44a85f2b11847b539987c35` | 是 |

`VERSION` 内容为 `0.3.0`（6 字节，含换行）。

安装位置：`/home/user/.doubao/agent_mode/workspace/.user_skills/make-sense/`（软链至 `/runtime/user_skills/make-sense`）。目录内只有上述 5 个文件，**不含** `evals/`、`evaluations/`、评分规范、案例映射、答案键或揭盲文件。

## 2. 隔离检查（不同时加载旧版）

| 检查项 | 结果 |
|---|---|
| 全盘 `make-sense` 目录 | 2 处：`/runtime/user_skills/make-sense`（即安装目录本体）、会话内仓库克隆 `tmp_clone/make-sense`（源码副本，不在技能搜索路径） |
| 是否存在 v0.2 残留运行包 | 无。v0.2 的 `SKILL.md` 已被替换，目录内无备份文件、无 `.bak` |
| 旧版是否可能被索引 | 否。技能索引只扫 `skills/` 与 `user_skills/`，克隆目录不参与 |
| 安装时间戳 | `2026-12-01 07:14:37`，五个文件同一秒写入，为原子覆盖 |

## 3. 宿主加载凭证核查

按任务要求，以下三类**都不算**加载凭证，已逐项排除：

1. 文件存在 → 只能证明“装上了”，不能证明“被加载”；
2. Agent 自述“已按 Make Sense 作答” → 自述不可核；
3. 安装成功提示 → 表述的是写入动作，不是索引动作。

可核的宿主机证据只有三处，逐一看结果：

| 证据源 | 可读性 | 得到什么 |
|---|---|---|
| `/runtime/.skills_state/state.json`（7,041 字节） | **不可读**：`-rw------- root:root`，当前进程为 user，无权读取 | 无法取得任何加载记录（名称/路径/版本/哈希均无） |
| `/runtime/.experience_state/` | **不可读**：`drwx------ root:root` | 同上 |
| 本会话系统注入的技能目录 | 可读（随会话上下文下发） | 含一条 `make-sense` 条目：名称 `make-sense`、描述“当用户对概念、信息、原因、方案或决策感到看不懂、拿不准、存在冲突或难以判断时，帮助识别关键未知、核验证据并把问题弄清楚；明确简单任务直接完成。”、位置 `/home/user/.doubao/agent_mode/workspace/.user_skills/make-sense/SKILL.md` |

该描述与 `SKILL.md` frontmatter 的 `description` **逐字相同**（71 字，v0.3 已压缩描述，v0.2 为 126 字版本，二者不同）。这条证据能证明：索引层确实指向 v0.3 的 `SKILL.md`。但它**不提供**版本号绑定、不提供内容哈希、也不证明内容已被注入任何一次推理上下文。

因此归档判定为：

- **索引级：命中**（名称、路径、描述三者与 v0.3 字节一致）；
- **加载级：无凭证**（宿主状态文件不可读，且本会话上下文中未出现 `SKILL.md` 正文注入块）；
- **最终：`load_status = unknown`**，且**不得**宣称“v0.3 已实际加载并生效”。

## 4. 会话隔离（结束旧会话、启动新会话）

| 项目 | 状态 |
|---|---|
| 旧会话（安装 v0.2 期间创建者） | 仍在运行，且其上下文已含 v0.2 时期的压测与审查结论 |
| 新会话 | 本主机**无独立会话创建入口**：不提供 `claude -p` 等 CLI、无模型 API 凭据、`create_agent` 会继承原始查询（见 `run-plan.md` 第 3 节实测） |
| 结论 | 无法在物理意义上“完全结束旧会话并启动干净新会话”；本会话继续运行不构成干净启动 |

## 5. 由此产生的阶段二前置风险

执行 Agent 必须与评分方隔离。当前唯一可用的执行体就是本会话主 Agent，而它已完整读过 `grading.json`、`functional-blind-KEY.json`、`reveal-key.md` 与 20 份既有回答。任何由它产出的“原始回答”都带答案先验，**不能**作为无偏执行数据。

这条限制不是工具缺失，而是**有效性缺失**。详见 `blocked-runs.md`。
