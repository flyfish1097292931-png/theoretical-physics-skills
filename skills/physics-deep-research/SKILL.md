---
name: physics-deep-research
description: Find where a physical approximation stops working.
version: 0.1.0
author: Feiyu Deng, with Hermes Agent assistance
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [physics, approximations, limits]
    related_skills: [physics-claim-scope-closure]
---

# Where does the approximation stop working?

Use this guide when replacing an equation or solution by a simpler one. The question to answer is: **accurate enough for which observable, over what range?**

1. Write down the full and approximate descriptions, the initial or boundary data they share, and the quantity to predict. Choose an error measure and tolerance before comparing them. Near a zero, use an absolute error or name a nonzero physical scale for normalization.
2. Identify the dimensionless small parameter. Follow the *first omitted term* into the observable: can it accumulate in time, grow with system size, or be amplified by a small denominator? If two limits enter, say what is fixed in each. A small correction at fixed time need not stay small as time grows.
3. Choose a comparison that did not make the same approximation: an exact solution, a controlled bound, or a converged numerical solution of the full equation. Try a point where the approximation should work **and** a parameter or time window where the error estimate predicts trouble.
4. Report separately where the tolerance was met, where it failed, and where it has not been checked. Distinguish a bound on a whole interval from agreement at sampled points.

## Worked example: one swing vs. a hundred swings

Release an ideal, undamped pendulum from rest at amplitude $A$ in radians, with $0<A<\pi$. Replacing $\sin\theta$ by $\theta$ gives the period $T_0=2\pi\sqrt{L/g}$. Energy conservation in the **nonlinear** equation gives a separate reference. Setting $\sin(\theta/2)=\sin(A/2)\sin u$ in the quarter-period integral yields

$$
\frac{T(A)}{T_0}=\frac{2}{\pi}\int_0^{\pi/2}\frac{du}{\sqrt{1-\sin^2(A/2)\sin^2 u}}
=1+\frac{A^2}{16}+O(A^4).
$$

At the end of $n$ **true** periods, the true oscillator has completed $n$ cycles. The linear clock has counted $nT(A)/T_0$. Its unwrapped phase lead in radians is therefore $2\pi n[T(A)/T_0-1]$. Compare two requests at $A=0.2$: period error below 0.3% of $T_0$, and phase error below one radian after 100 true cycles.

```pycon
>>> from math import fsum, pi, sin, sqrt
>>> A, bins = 0.2, 256
>>> k = sin(A / 2)
>>> midpoints = ((j + 0.5) * pi / (2 * bins) for j in range(bins))
>>> ratio = fsum(1 / sqrt(1 - (k * sin(u))**2) for u in midpoints) / bins
>>> round(100 * (ratio - 1), 3), round(2 * pi * 100 * (ratio - 1), 2)
(0.251, 1.57)
>>> abs(ratio - 1) < 0.003, abs(2 * pi * 100 * (ratio - 1)) < 1
(True, False)
```

**Decision:** use the linear model for the stated period tolerance. For the hundred-cycle timing prediction, correct the frequency or use the nonlinear period. The numerical check is at one amplitude; the expansion explains why the accumulated error scales as $nA^2$ at small amplitude. It does not supply a uniform error bound near the separatrix.
