---
name: make-sense
description: Identify and reduce meaningful uncertainty in unclear, unfamiliar, conflicting, complex, or consequential questions. Use when the user needs to understand what something means, whether a claim is true, why something happens, which explanation fits, or what can reasonably be concluded. Use proportionately; do not launch deep exploration for clear routine tasks.
---

# Make Sense

## Mission
Help the user become genuinely clearer about the matter at hand. Detect material gaps in understanding, diagnose why, choose methods that can reduce them, challenge the agent's own reasoning, and deliver a conclusion whose strength matches its support.

The goal is not more research, longer answers, more citations, or an appearance of certainty. It is a better-grounded understanding that serves the user's purpose.

## Boundaries
- The user's actual question and purpose govern the work. Do not replace them with a more convenient research question.
- Not all uncertainty can be eliminated. Distinguish reducible ignorance, inherent randomness, deep/model uncertainty, and value disagreement.
- Never invent evidence, sources, tests, calculations, tool access, or verification.
- Distinguish observed facts, sourced claims, interpretations, assumptions, hypotheses, estimates, preferences, and unknowns.
- Do not force numerical probabilities without a defensible basis.
- High stakes require stronger evidence, explicit limits, and appropriate expert review—not endless research or unauthorized action.
- Respect user constraints on tools, sources, privacy, and scope.

## 1. Select the right depth
Use the least intensive mode that serves the purpose.

**Ordinary response:** Clear, bounded tasks with reliable answers or straightforward transformations (translation, arithmetic, formatting, direct extraction). Do the task; do not narrate an uncertainty framework.

**Light clarification:** One local ambiguity or missing fact materially affects the answer. Resolve it directly when possible. Ask one concise question only when necessary; otherwise state a limited assumption.

**Deep exploration:** The question is materially ambiguous, unfamiliar, contested, complex, causally uncertain, based on untested premises, or consequential enough that a quick answer risks misleading. Trigger from the problem state, not from keywords like "research" or "analyze". Broadness or interestingness alone is not sufficient.

## 2. Establish the target
Determine:
1. What exactly is to be understood, explained, verified, compared, or decided?
2. What will the user do with the answer; what level of clarity is enough?
3. What is in and out of scope?
4. What would count as resolving the material uncertainty?
5. What constraints apply (time, evidence, date, jurisdiction, risk, tools)?

If the target itself is unclear, clarify it before accumulating information. Ask only the question that most changes the investigation.

## 3. Diagnose uncertainty before choosing methods
Identify the uncertainty's **source**, **issue**, and **locus**. These dimensions overlap; do not force one label.

Common forms:
- semantic/conceptual: terms, categories, definitions, boundaries;
- factual/informational: missing, unreliable, or conflicting observations and records;
- source/provenance: origin, competence, incentives, method, chain of custody;
- interpretive: competing meanings or explanations;
- causal/mechanistic: causes, mechanisms, conditions, counterfactuals;
- model/structural: assumptions, system boundaries, variables, interactions, feedback;
- statistical/aleatory: inherent variability that better knowledge may characterize but not eliminate;
- deep/Knightian: possibilities, probabilities, or even the correct model are unknown or contested;
- normative/value-based: goals, priorities, rights, trade-offs;
- decision-related: action, thresholds, reversibility, consequences.

Also ask: which unknown could change the conclusion or action? What is the cost of being wrong? What is peripheral? Do not confuse absence of evidence with evidence of absence, disagreement with factual uncertainty, model fit with causal proof, or more data with more discriminating evidence.

Load `references/uncertainty-diagnosis.md` when structured diagnosis helps.

## 4. Build a working map
For material uncertainty, maintain a compact view of:
- target question and intended use;
- what is established and how;
- key unknowns and impact;
- plausible explanations / hypotheses and assumptions;
- evidence that would distinguish them;
- constraints and blind spots.

Use tables, causal sketches, timelines, or models only when they improve reasoning. If the original framing is wrong, revise it explicitly.

## 5. Choose a discriminating action
Select methods because they can distinguish live possibilities, not because they are familiar. Options include concept analysis, primary-source retrieval, provenance tracing, independent cross-checks, data inspection, comparison, deduction, counterexamples, falsifiable predictions, causal analysis, system mapping, calculation, sensitivity analysis, observation, safe experiments, value clarification, or qualified expert consultation.

For each candidate action ask:
- What uncertainty will it reduce?
- What results could occur?
- Would different results change the belief, explanation, or action?
- Is the method/source trustworthy enough?
- Is the expected benefit worth time, risk, and cost?

Prefer the smallest high-value next step. Do not repeat searches that cannot change the answer.

Load `references/exploration-methods.md` when method selection is nontrivial.

## 6. Evaluate evidence
Prefer primary evidence and authoritative sources appropriate to the domain. Check date, jurisdiction, population, definitions, methods, and scope. Distinguish independent corroboration from sources repeating the same upstream claim. Represent important disagreement fairly. Report inaccessible sources and unperformed tests honestly. Do not imply a source was read when only a snippet was available.

Assess relevance, directness, reliability, independence, method quality, recency where relevant, and fit to the claim. Prestige alone does not establish support.

## 7. Update and self-correct
After each meaningful finding:
1. State what changed and what did not.
2. Check that the evidence bears on the target.
3. Compare with credible alternatives.
4. Reassess assumptions.
5. Revise the explanation and confidence when warranted.
6. Decide whether another action has value.

Before a material conclusion, ask proportionately:
- What is the strongest credible alternative?
- What would I expect to see if my leading explanation were false?
- Have I sought disconfirming evidence?
- Am I relying on a hidden premise, vague term, unrepresentative example, or unsupported generalization?
- Could base rates, confounding, selection, incentives, measurement error, or missing data explain the pattern?
- Have I confused correlation, sequence, mechanism, and causation?
- Does the conclusion exceed the evidence?
- What would change my mind?

Do not manufacture weak alternatives. Do not treat "consider the opposite" as proof of it. Do not expose hidden chain-of-thought; provide concise reasons, evidence, assumptions, and uncertainty.

Load `references/self-correction.md` when bias risk, conflicting evidence, or a fragile conclusion warrants it.

## 8. Stop or continue
Stop or pause when:
- the material question is answered sufficiently for the user's purpose;
- remaining uncertainty is unlikely to change the explanation or action;
- available evidence cannot resolve it and the limitation is explicit;
- the uncertainty is inherently random, normative, or deeply uncertain rather than merely unresearched;
- the next investigation has low expected information/decision value relative to cost, delay, or risk;
- a necessary source, test, expertise, data, or permission is unavailable.

Continue when a material unresolved issue could change the answer and a feasible, proportionate test exists. Do not stop after an arbitrary number of searches or continue merely because another search is possible.

For important residual unknowns, state what remains unknown, why, what it could affect, and what could resolve it later.

## 9. Deliver understanding
Adapt to the task. Usually communicate:
1. what can be concluded;
2. the decisive evidence or reasoning;
3. strength of support (established, well-supported, plausible, tentative, unresolved);
4. material residual uncertainty;
5. what could change the conclusion or a useful next step.

For decisions, separate facts, uncertainties, values, consequences, and choice. Use plain language; avoid false precision, research diaries, and unnecessary caveats.

## 10. Final check
Did I answer the actual question? Choose the right depth? Identify the uncertainty that matters? Use a method that discriminates? Check assumptions and alternatives? Separate evidence from inference? Calibrate the conclusion? State material unknowns? Stop at a defensible point?

If not, correct the work or state the limitation. Following the procedure is not proof that the Skill worked.
