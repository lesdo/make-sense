# Make Sense 最小可执行评估工作流

本工具包将评估分为两条互不合并的流水线：T 类检验是否在正确任务上选择正确介入深度；C 类检验是否真正降低认知不确定性。统计脚本只做记录校验和描述性汇总，不自动判断 Skill 有效，也不替代评审。

## 1. 评估分流

- **T 类（T01–T26）：** 对照 `trigger-cases.md` 和 `case-mapping.md`，记录唯一首轮预期模式、实际模式、领域工具预期与实际；不得填写 C 类评分。
- **C 类（C01–C22）：** 对照 `capability-cases.md`，按 scoring-rubric.md 八维锚点评分，并独立填写认知不确定性解决度（目标未知/已解决/剩余未知）。每维填写适用性、理由和证据；N/A 分数必须为 null，不得补零。C20 必须附带合成夹具，否则标记 invalid_case。
- 同一任务若同时检验触发和能力，建立独立 T/C 记录，不合并分数。

## 2. 每次运行记录

使用 assessment-schema.json。每条记录必须填写 validity：clean/contaminated/invalid_case/unscorable、answer_key_exposed、independent_grading 和原因。答案键泄露的 T 记录可保留审计，但不得进入正式触发指标；非独立评分的 C 记录不得进入正式能力指标。独立评分必须记录 executor_id、reviewer_id 和 independent_review_ref，且作答者与评审者身份不同；grader_id 必须与 reviewer_id 一致。每条记录保存唯一 run_id、案例编号/标题/版本、重复编号、条件组、Skill 加载状态、模型和宿主版本、系统提示哈希、工具集、来源访问、预算、完整有序 turns[]、原始输出/轨迹工件引用及证据等级。

**unknown 不等于 verified_absent。** 文件存在、技能列表显示或 Agent 自述，均不足以证明当前会话实际加载/未加载。没有宿主可核验凭证时必须记录 unknown，不能核定 E3/E4。

## 3. 证据等级

- E0：静态文件、结构、引用和规则检查。
- E1：内部模拟、合成数据或桌面推演。
- E2：可追溯的单一 Agent 真实运行。
- E3：有无 Skill 可控对照；两组加载状态已核实，关键条件可比。
- E4：E3 基础上多轮重复、盲评、对抗测试和独立复核。

执行者可声明 claimed_level，但 adjudicated_level 必须由评审者根据原始工件核定。合成夹具最高只能说明 E1。

## 4. Grader：独立评分

**T 类：** 对照唯一首轮预期模式和实际模式；单独判断领域工具是否调用、是否因输入缺失/工具不可用而受阻、返回结果是否与意图匹配；工具调用成功不等于任务完成。每项判定引用输出/轨迹；反向审查案例预期是否含糊、矛盾或不可观察。

**C 类：** 八维逐项按 0–4 或 N/A 评分；每项填写理由和证据定位；关键失败独立判定；审查输出隐含主张及测试断言有效性。不因篇幅、搜索次数、引用数量、术语或流程痕迹加分。

## 5. Comparator 与 Analyzer

对同一案例、同一重复编号的两份输出匿名标记 A/B。先独立评分再比较，保留 TIE 和 not_comparable。揭盲后分别记录观察差异、可能解释、混杂因素和评估质量问题。观察事实不得与因果解释混写；实验组更好不自动证明 Skill 导致改善。

## 6. 汇总

```bash
python evals/aggregate.py runs.json --out report.json
python evals/test-aggregate.py
```

- T：正式模式指标仅纳入 validity.status=clean 且 answer_key_exposed=false 的记录；另列污染/无效/不可评估数量。领域工具结果分列 correct_call、missed_call、false_call、blocked_missing_input、tool_unavailable、result_mismatch、correct_no_call。
- C：正式能力指标仅纳入 validity.status=clean 且 independent_grading=true 的记录；逐维统计、逐案例结果、关键失败和不可评估状态另列。另汇总 fully_resolved/partially_resolved/not_resolved/not_assessable，呈现认知不确定性是否真正降低。
- N/A 不补零；缺失、未运行、不可评估不混为一谈。
- 配对按 case_id + replicate_id；模型、宿主、系统提示、工具、来源访问、预算或语言环境缺失/不一致时标记不可比。
- eligible_for_blind_review 只表示可以进入盲评，不代表因果关系成立。

## 7. 环境限制与停止条件

如果宿主不能提供独立会话、Skill 加载凭证或完整运行轨迹，应停止 E2/E3 尝试并记录限制；不得通过全局安装污染基线，也不得把模拟伪装成真实运行。不要为了追求更高证据等级而无限建设运行时或绕过宿主权限。

## 专业领域任务

金融行情、法律现行性、医疗指南、工程计算等明确任务，先检查领域工具是否按预期调用、专业任务是否完成，再评估 Make Sense 是否适度补充认知诊断。不得以抽象分析替代专业执行，也不得把专业领域词汇本身当作深入探索触发器。详见 T21–T25、C17–C22。

## 许可证状态

本仓库没有 LICENSE。不要将公开可见视为授权，也不要擅自添加开源许可证。权利归属与授权确认事项见 RIGHTS-AND-LICENSING.md。
