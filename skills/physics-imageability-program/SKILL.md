---
name: physics-imageability-program
description: Identify what a physics diagram lets you infer.
version: 0.1.0
author: Feiyu Deng, with Hermes Agent assistance
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [physics, diagrams, geometry]
    related_skills: [physics-publication-figures]
---

# What can you read off a physics diagram?

Use when a feature of a picture is doing work in an argument. A single figure may combine a **teaching sketch** (suggests an idea), a **structural diagram** (encodes relations such as adjacency or allowed transitions), and **calibrated geometry** (a specified length, area, or angle determines a quantity). Classify the *inference*, not the whole picture.

1. Pick one proposed reading: “these two states are connected,” “this curve is a path in space,” or “this distance gives the energy.” State what the points, axes, edges, labels and arrows represent. Say whether time is shown and how.
2. Redraw the same physical case in another allowed way: change axis units, bend an edge, or relabel equivalent states while carrying their labels and rules along. If the reading changes, identify a missing scale, metric, or convention before attributing it to the system.
3. Test one reading against the equations or an independent observation. For a quantitative reading, give the conversion from drawing coordinates back to the observable. If no conversion exists, retain only the structural content you can justify.

## Worked example: stretching a phase portrait

In dimensionless canonical variables the harmonic oscillator has $H=(q^2+p^2)/2$. A point on the curve specifies a state; the curve traces that state's evolution in **phase space**, not the bob's track in ordinary space. Draw the same orbit first with $x=q,\ y=p$ and then with $x=q,\ y=2p$.

![The same oscillator orbit in two plots: doubling the displayed momentum changes a circle into an ellipse. The marked state moves from (0,-1) to (0,-2).](assets/phase-portrait.svg)

```pycon
>>> states = [(1, 0), (0, -1)]
>>> display = [(q, 2*p) for q, p in states]
>>> [x*x + y*y for x, y in display]       # squared display radius
[1, 4]
>>> [x*x + (y/2)**2 for x, y in display]  # twice the physical energy
[1.0, 1.0]
```

**Decision:** the energy is recoverable in either plot, with the matching axis conversion. Roundness and the raw display radius are not properties of the oscillator independent of that conversion. An unmarked closed orbit does not by itself give the time taken to traverse it.

For contrast, in an ordinary momentum-space Feynman diagram you can bend an internal line without changing the graph, its labels, or its amplitude rules. Its connectivity matters; its length on the page is no measurement of a particle's flight distance.
