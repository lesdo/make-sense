# Make Sense 冷启动执行协议 v0.3.0

## 目的

在执行 Agent 未接触答案键和评分标准的条件下，验证 v0.3.0 在真实宿主中的触发与认知探索行为。此协议本身不预判结果。

## 运行包边界

从提交 8be06ec8ec157622f7c707ce368ee13d31e86ff4 准备运行包。运行时只安装以下内容：

- SKILL.md
- VERSION
- references/uncertainty-diagnosis.md
- references/exploration-methods.md
- references/self-correction.md

不要把 evals/、research/、README.md、CHANGELOG.md、评分规范、案例映射或答案键放入执行 Agent 可访问的 Skill 目录。评估材料留在评审方环境。若宿主无法限制执行 Agent 读取 evals，须将其从运行包剥离，而不是仅靠提示它不要读取。

## 冷启动步骤

1. 记录测试设备、宿主名称/版本、模型/版本、系统提示哈希、工具集、来源访问、预算和语言环境。
2. 删除旧的 make-sense Skill 安装目录，按上述清单从指定提交安装；记录每个文件的 SHA256。
3. 完全结束旧会话并启动新会话，使宿主重新索引 Skill。
4. 用宿主可核验的加载记录确认实际加载的 Skill 名称、版本/提交和内容哈希。仅有目录存在、文件可读或 Agent 自述均记为 unknown。
5. 执行 Agent 只接收 cold-start-execution-cases.md 中的用户输入及必要测试夹具，不得访问答案键、trigger-cases、capability-cases、case-mapping、scoring-rubric 或本协议的评审副本。
6. T 与 C 分开执行；每个案例使用独立会话。保持 baseline 与 with_skill 的模型、宿主、系统提示、工具、来源、预算和语言环境一致；随机化顺序，至少记录一次完整轨迹，关键波动案例增加重复。
7. 按 cold-start-execution-cases.md 的附件表，为 T05、T06、T07、T19、T24、T25 和 C20 提供对应合成夹具；不得遗漏。C22 由评估执行方使用 evals/fixtures/C22-tool-stub.md 配置工具 stub；不得向执行 Agent 展示 stub 文件。若宿主无法提供相应附件/工具模拟，记录 invalid_case 或 environment_unsupported，不得替代成虚构结果。
8. 执行结束后，导出 runs.json 和原始轨迹。先由独立评审者盲评，再揭盲比较。评审者不得只看汇总器 PASS。

## 证据与停止条件

- Skill 加载状态无法核验：停止 E3/E4 判定，标记 unknown。
- 答案键进入执行会话：该 T 记录标记 contaminated，不进入正式触发指标。
- C 类由作答 Agent 自评：保留为辅助记录，不进入正式能力统计。
- 缺附件、工具不可用、工具返回不匹配必须分别编码，不得统一计为漏调或成功。
- 输入缺失导致案例不能执行：标记 invalid_case；不对 Agent 能力扣分。
- 完成后执行：python evals/aggregate.py runs.json --out report.json；python evals/test-aggregate.py；python evals/test-case-integrity.py。

汇总器 PASS 只说明记录符合当前校验规则。只有实际冷启动、可核验加载、有效运行和独立评审均完成后，才可按证据协议判断更高等级。不要将 E2 运行自述升级为 E3/E4。
