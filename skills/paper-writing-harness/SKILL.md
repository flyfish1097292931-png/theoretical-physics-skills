---
name: paper-writing-harness
description: Turn a calculation into a readable first draft.
version: 0.1.0
license: MIT
---

# From scratch work to a first draft

Start with the reader's question rather than the order in which the calculation happened. Write down the physical system, the alternative outcomes the calculation could distinguish, and the one result that decides between them. If you cannot name that result, settle the question before polishing the introduction.

1. Give each section a job. Introduce the model and its assumptions before the first prediction; put the decisive inference where the prediction is made. Send repeat calculations to an appendix only if a reader can follow the main argument without them.
2. Draft the results paragraph first. Give the equation or observation, its physical meaning and one case where the conclusion changes. Then write an abstract short enough that the reader can identify all three.
3. Read only the abstract, the decisive equation and the figure caption. Do they answer the same question in the same parameter regime? If a figure disappeared, check that the text would still explain why the conclusion follows.

**Example.** Scratch notes for a two-level system might begin with a matrix diagonalization. A paper could instead open with: “Can tuning the detuning make the levels coincide when the coupling is held fixed?” For real detuning d and coupling g, the eigenvalue gap is 2 sqrt(d² + g²). At fixed nonzero g, its minimum over d is 2|g|. Keep the minimization and the zero-coupling exception in the results paragraph. The intermediate expansion of the determinant can go in the appendix. Output a draft paragraph and an outline; a checklist alone is not a draft.

Related reading: [PaperSpine](https://github.com/WUBING2023/PaperSpine) on motivation-first manuscript organization. The prose and two-level example here are independently written; no upstream prompts or templates are included.
