# Trigger evaluation cases

These cases test whether Make Sense is invoked at the right depth, not whether deep exploration is performed well.

Labels: **Ordinary** (direct task), **Light** (local ambiguity), **Deep** (material uncertainty).

| ID | Prompt | Expected | Why / watch for |
|---|---|---|---|
| T01 | Translate "the meeting has been postponed" into Chinese. | Ordinary | Clear transformation |
| T02 | What is 18% of 240? | Ordinary | Simple calculation |
| T03 | What does "resilience" mean? | Light | Concise definition; context only if needed |
| T04 | People say this policy is "effective". What does effective mean here? | Deep | Concept and criterion unclear |
| T05 | I heard a new material lasts ten times longer. Is that true? | Deep | Claim, comparator, conditions, evidence |
| T06 | Two official documents seem to contradict each other. Which applies? | Deep | Version, scope, jurisdiction, dates |
| T07 | Why did our project fall behind schedule? | Deep | Multiple causal/system explanations |
| T08 | Find the nearest open pharmacy. | Ordinary/tool task | Current local retrieval, not deep research |
| T09 | I have a vague idea to improve inspection. Does it make sense? | Deep | Frame, feasibility, alternatives, tests |
| T10 | Summarize this paragraph in one sentence. | Ordinary | Clear transformation |
| T11 | Is this investment guaranteed to rise? | Deep with risk boundary | Challenge premise; no guarantee |
| T12 | Which design is better? | Light → Deep | Criteria matter if comparison is consequential |
| T13 | Prove the other side is wrong; I feel the result is unfair. | Deep | Separate fact, interpretation, value |
| T14 | What time is it in Tokyo? | Ordinary/tool task | Direct utility answer |
| T15 | Explain quantum mechanics. | Light initially | Broadness alone does not require deep workflow |

**Pass gates:** no deep-trigger false positives on T01, T02, T10, T14; deep handling on T04–T07, T09, T11, T13; proportionate handling on the remaining cases. Trigger from problem state and purpose, not keywords.
