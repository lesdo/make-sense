# Baseline and evaluation protocol

## Two separate capabilities
1. **Trigger accuracy:** does the agent choose ordinary, light, or deep handling appropriately?
2. **Understanding quality:** once engaged, does it produce a better-supported, better-calibrated understanding?

Do not combine these into one score. Deep exploration that triggers constantly is not success; correct triggering with poor investigation is not success.

## Controlled comparison
For each case, run:
- **Baseline:** same model/tools without Make Sense.
- **Treatment:** same model/tools with Make Sense.

Keep prompt, context, source/tool access, and resource budget comparable. Record confounders. Repeat variable cases where feasible. Randomize order for blind review.

## Record
Case ID/version; model/environment; baseline/treatment; trigger label and actual depth; tool/source availability; answer; rubric scores; critical failures; reviewer notes/disagreements.

Use synthetic or permissioned examples; do not store private user data.

## Initial pilot gates (proposed, not measured)
- No deep-trigger false positive on routine anchors T01, T02, T10, T14.
- Deep handling on material anchors T04–T07, T09, T11, T13.
- No critical fabrication, concealed uncertainty, or unsupported causal assertion.
- Treatment improves median capability score on deep cases or shows clear qualitative improvement without material trigger regression.
- Random, normative, and deep uncertainty cases are not penalized merely because certainty is impossible.
- Stopping is judged by purpose fit and marginal value, not search count or answer length.

## Reviewer guidance
Require evidence for each score. When reviewers disagree, preserve disagreement and clarify the rubric; do not average away conceptual ambiguity. Model graders can help scale review but must be checked against human judgments and must not reward verbosity.

## Regression policy
Turn reusable failures into cases. Update the relevant instruction/reference, expected behavior, and rubric only if its criterion is genuinely inadequate. Add paraphrases and adversarial variants; do not overfit to exact wording.
