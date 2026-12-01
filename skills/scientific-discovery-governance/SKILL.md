---
name: scientific-discovery-governance
description: Test which part of a physical analogy transfers.
version: 0.1.0
author: Feiyu Deng, with Hermes Agent assistance
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [physics, analogies, modeling]
    related_skills: [physics-idea-sharpener]
---

# When can you borrow a solution from another system?

Use when an equation, diagram, or mechanism in one field looks familiar from another. Pick **one result** to transfer: for instance a propagator, a decay time, or a conservation law. A shared differential equation alone does not specify its solutions or their physical interpretation.

1. Make a dictionary for the states, units, evolution parameter, coefficients, initial data, boundary conditions, and output that enter that result. Mark anything on the target side that has no counterpart.
2. Take one allowable source state. Compare *evolve then map* with *map then evolve*. For an exact transfer this must agree throughout the claimed class, and mapped states must satisfy the target constraints. For an approximate transfer, state the discrepancy and regime. An example can disprove the dictionary; one success does not prove it generally.
3. Ask what the dictionary discards. Predict a case where the mathematical solution still exists but the target interpretation fails. State precisely what can still be reused after that failure.

## Worked example: heat exchange and a random walker

Consider two cells of equal heat capacity, insulated from their surroundings. In a discrete heat-exchange model, the hotter cell cools and the cooler cell warms by $r$ times their initial temperature difference in one step. Write $h=(h_1,h_2)$ for temperatures relative to a reference. The update is

$$
S=\begin{pmatrix}1-r&r\\r&1-r\end{pmatrix},\qquad h'=Sh.
$$

For $0\le r\le1$, the same matrix moves a random walker between two sites, with probability $r$ of switching. In the heat example below take $r=1/4$. If $h_i\ge0$ and $H=h_1+h_2>0$, then $p=h/H$ is a probability vector. Each column of $S$ sums to one, so $H$ is conserved; its entries are nonnegative, so the map stays in the probability simplex. Thus $(Sh)/H=S(h/H)$ at *every* step for these data.

```pycon
>>> from fractions import Fraction as F
>>> r = F(1, 4)
>>> def step(pair):
...     a, b = pair
...     return ((1-r)*a + r*b, r*a + (1-r)*b)
>>> h = (3, 1)
>>> p = tuple(F(x, sum(h)) for x in h)
>>> tuple(x / sum(h) for x in step(h)) == step(p)
True
>>> step(p)
(Fraction(5, 8), Fraction(3, 8))
>>> signed = step((2, -1))
>>> sum(signed) == 1, all(x >= 0 for x in signed)
(True, False)
```

**Decision:** borrow the update matrix and its decay modes. A signed temperature deviation can evolve under the same update and even sum to one, yet still fail to be a probability distribution. The dictionary does not identify a heat fluctuation with a particle's path. In a continuum transfer, also match the diffusivity and boundary conditions before reusing a heat kernel.
