---
name: physics-executable-formula-library
description: Test a Wolfram formula against an independent calculation.
version: 0.1.0
license: MIT
---

# Test the formula, not just its implementation

Specify the domain, observable, units and ordering conventions before implementing a formula. Keep the defining model separate from the candidate expression; rewriting the same expression twice does not give an independent expected value.

1. Choose exact inputs that exercise a simple limit and at least one nontrivial parameter. Add a symmetry or limiting case with a stated reason. Reject unevaluated expressions, missing cases and ambiguous orderings rather than treating a completed kernel run as success.
2. Derive the expected quantity from a separate route. For a real symmetric two-level Hamiltonian with diagonal entries d and -d and both off-diagonal entries g, compare the analytic gap with the difference of the **sorted** eigenvalues of the matrix. Do not rely on the order returned by the eigensolver.
3. Deliberately change a coefficient in the candidate expression, keeping the model fixed. If the tests remain green, they have not constrained that coefficient. Report which cases discriminate; a finite set of matches is not a proof for all inputs.

Run the [independent Wolfram check](../../examples/two-level/check.wl) from the repository root with `wolframscript -file examples/two-level/check.wl`. The zero-coupling check cannot see a doubled coupling. At d = 0 and g = 1/2 the correct gap is 1, while the mutated expression gives 2. The test succeeds only if it both accepts the right expression and detects the wrong one.
