---
name: mathematica-notebook-semantic-qa
description: Recompute a research notebook from a fresh kernel.
version: 0.1.0
license: MIT
---

# Can the recipient regenerate the result?

Test the file the recipient will open. A saved Output cell can survive deletion of the Input that produced it. A separate script that computes the same number is useful corroboration, but does not establish that the notebook works.

1. Arrange inputs in physical order: assumptions and definitions, construction of the observable, results, then checks. Give each nontrivial input a short explanation of its role. Avoid a dependency on a previous interactive session, an absolute path, or a global variable left by another notebook.
2. Open a copy in a new kernel. Remove saved output and evaluate from the top. Require the expected table dimensions and column meanings, the expected plot or other visible result, and a final check that yields a literal success value. Inspect the rendered output as well as the numeric result.
3. If a quick mode exists, use the same calculation on fewer points. Test quick and full separately. State which mode generated saved output. Delete one required definition in a disposable copy and confirm that a fresh run no longer succeeds.

Try the [self-contained notebook](../../examples/two-level/gap.nb) in Mathematica. It contains its own matrix and gap definitions; no package or data download is needed. By default it uses the full grid. For a quick run set the environment variable `GAP_GRID` to `Quick` before starting the kernel. The displayed points are samples, while the lower bound follows from the analytic expression for real parameters. The final cell checks the gap at the center as well as agreement over the grid.
