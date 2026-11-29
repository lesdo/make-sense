# Research synthesis and design rationale

This synthesis records what mature practices contribute, what Make Sense adopts, and where transfer must be limited. It is not a claim that one theory solves general-purpose understanding.

## 1. Agent Skill architecture: progressive disclosure
**Sources**
- Anthropic, Agent Skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Anthropic, Equipping agents with Agent Skills: https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills

**Contribution:** small metadata entry point, main instructions, and linked references loaded only when needed.

**Adopted:** one root `SKILL.md`, concise metadata, and focused references. No custom runtime is required.

**Limit:** packaging and context management do not prove reasoning quality. Portability depends on host support for the Skill format and file access.

## 2. Uncertainty taxonomy: diagnose before acting
**Source:** Han, P. K. J., Klein, W. M. P., & Arora, N. K. (2011), "Varieties of Uncertainty in Health Care: A Conceptual Taxonomy." https://doi.org/10.1177/0272989X10393976

**Contribution:** uncertainty can be characterized by source, issue, and locus; distinct forms may require distinct responses.

**Adopted:** diagnose those three dimensions and distinguish semantic, factual, interpretive, causal, model, aleatory, deep, normative, and decision uncertainty.

**Limit:** the paper is health-care-specific. Transfer the diagnostic structure, not all domain categories as universal.

## 3. Critical thinking and scientific inquiry
**Contribution:** critical-thinking practice checks clarity, accuracy, relevance, assumptions, logic, depth, breadth, and fairness. Scientific inquiry emphasizes testable claims, observations, predictions, and revision.

**Adopted:** clarify the target; distinguish evidence from inference; expose assumptions; compare credible alternatives; seek discriminating observations; revise when evidence changes.

**Limit:** not every meaningful question is experimentally testable. Historical, interpretive, and ethical questions need methods suited to their subject. Falsifiability is not a universal test for all claims.

## 4. Value of information and stopping
**Source:** Bhattacharjya, D. & Deleris, L. A. (2014), "The Value of Information in Some Variations of the Stopping Problem." *Decision Analysis*, 11(3), 189–203. https://doi.org/10.1287/deca.2014.0298

**Contribution:** information has value relative to the decisions/outcomes it could change; stopping is part of sequential investigation.

**Adopted:** assess whether another action could materially change understanding or action relative to cost, delay, and risk. Separate sufficient understanding from certainty.

**Limit:** formal expected-value calculations need defensible probabilities, utilities, and decision structure. Use qualitative reasoning when unavailable.

## 5. Evaluation-driven development
**Sources**
- OpenAI, Evaluation best practices: https://developers.openai.com/api/docs/guides/evaluation-best-practices
- OpenAI, Evaluate agent workflows: https://developers.openai.com/api/docs/guides/agent-evals

**Contribution:** define objectives, build representative datasets, specify task-specific graders, compare iterations, include edge/adversarial cases, and inspect traces for workflow failures. Numerical scores need qualitative review.

**Adopted:** separate trigger evaluation from capability evaluation; use scenarios, explicit anchors, baseline comparison, pass/fail gates, and regression cases.

**Limit:** model graders can be biased by verbosity, order, and evaluator assumptions. Automated scores cannot replace expert review. OpenAI documentation notes deprecation of its Evals platform, so this repository keeps portable evaluation specifications rather than depending on one hosted product.

## 6. Integrated design
These practices solve different problems:
| Practice | Question | Use |
|---|---|---|
| Progressive disclosure | How package capability? | Small core, on-demand references |
| Uncertainty taxonomy | What kind of uncertainty? | Diagnose before method selection |
| Critical thinking | Is framing/reasoning sound? | Audit assumptions and inference |
| Scientific inquiry | What observation tests this? | Discriminating tests and revision |
| Value of information | Is more exploration worth it? | Proportionate exploration and stopping |
| Evaluation-driven development | Does it perform better? | Separate trigger and capability tests |

Integrated loop: **Target → Diagnose → Select discriminating action → Gather evidence → Update → Challenge → Stop or continue → Deliver calibrated understanding.**

This is adaptive, not a rigid checklist. User purpose and uncertainty structure determine which parts are needed.
