# Make Sense

**Make unclear things clear.**

Make Sense is a general-purpose agent skill for recognizing and reducing meaningful cognitive uncertainty. It helps an agent discover what is not yet understood, diagnose why, choose proportionate ways to investigate, test its own reasoning, and communicate what is known, uncertain, and still unresolved.

It is not a research-for-its-own-sake workflow, a search wrapper, a domain expert, or a promise that every question has a certain answer.

## Core outcome

Help the user reach the clearest, best-supported understanding that is reasonably attainable for their purpose, while making remaining uncertainty visible.

## Scope

Use Make Sense when a task contains meaningful uncertainty: an unclear concept, unfamiliar subject, ambiguous request, conflicting information, competing explanations, untested assumptions, causal claims, complex systems, or a consequential judgment whose basis is unclear.

Do not invoke deep exploration for routine tasks with clear intent and reliable answers. Resolve small ambiguities proportionately.

## First release

The first release is one complete, portable Skill with a concise entry point and three supporting references:

- **Diagnosis** — identify the object, source, type, and significance of uncertainty.
- **Exploration** — choose methods that can discriminate between plausible possibilities.
- **Self-correction** — challenge assumptions, evidence selection, reasoning, and conclusions.

Evaluation cases test both whether the Skill is invoked appropriately and whether it improves the resulting understanding.

## Repository map

- `SKILL.md` — runtime instructions and routing.
- `references/` — detailed methods loaded only when relevant.
- `research/` — theoretical synthesis and design rationale.
- `evals/` — trigger cases, capability cases, scoring rubric, and baseline protocol.
- `CHANGELOG.md` — release history.

## Design principles

1. Diagnose before choosing a method.
2. Let the question determine the method; do not force every task through one procedure.
3. Distinguish evidence, inference, assumption, opinion, and unknown.
4. Seek discriminating evidence, not merely more information.
5. Actively test credible alternatives and the agent's own reasoning.
6. Calibrate confidence to the strength and limits of support.
7. Distinguish reducible ignorance from irreducible randomness, value disagreement, and deep uncertainty.
8. Stop when the purpose is adequately served and further exploration has low expected value.
9. Never imply that an unresolved question has been settled.

## Status

Initial repository scaffold. The first Skill specification and evaluation suite are under active development; no performance claim is made yet.
