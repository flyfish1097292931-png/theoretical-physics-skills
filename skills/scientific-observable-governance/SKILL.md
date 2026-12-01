---
name: scientific-observable-governance
description: Track what changes when you redefine an observable.
version: 0.1.0
author: Feiyu Deng, with Hermes Agent assistance
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [physics, observables, measurement]
    related_skills: [physics-preclaim-registration]
---

# Are you still measuring the same thing?

Use when replacing a raw quantity by a magnitude, ratio, subtraction, filtered signal, or fitted proxy. Keep the original definition long enough to test the replacement on the **same states or records**.

1. Write both definitions as operations, in order: what is read on one state or trial, which reference and units are used, how trials are weighted, and when an average or limit is taken. Keep the ensemble and sample selection fixed unless changing them is part of the question.
2. Decide which relationship the argument needs: exact equality, conversion by a known factor, an approximation in a stated regime, or just a useful correlation. Write the condition for that relationship. Dividing by a fluctuating reference or moving a nonlinear operation across an average needs a check.
3. Look for a symmetry, cancellation, or pair of states that separates the definitions. Compute both on identical inputs. If only a processed summary remains and the lost information matters, report that the old measurement cannot be recovered from it.
4. Give the two quantities different labels. Identify the specific conclusions that survive the change and those that must be tested again. Keep both columns if they answer useful, different questions.

## Worked example: magnetization with and without its sign

Take two independent, unbiased spins $s_i=\pm1$ in zero field. All four configurations have equal weight. Their magnetization per spin is $m=(s_1+s_2)/2$. Spin reversal changes its sign but leaves $|m|$ untouched.

```pycon
>>> from fractions import Fraction as F
>>> from itertools import product
>>> m = [F(a + b, 2) for a, b in product((-1, 1), repeat=2)]
>>> signed_mean = sum(m) / len(m)
>>> mean_magnitude = sum(abs(x) for x in m) / len(m)
>>> signed_mean, mean_magnitude
(Fraction(0, 1), Fraction(1, 2))
>>> abs(signed_mean) == mean_magnitude
False
```

**Decision:** the signed mean answers whether the ensemble selects a direction. The mean magnitude gives the average size of the net magnetization per spin, regardless of sign. It is positive here even though the spins do not interact. That positive value alone cannot establish spontaneous symmetry breaking. Taking an absolute value *after* averaging cannot recover the second statistic.
