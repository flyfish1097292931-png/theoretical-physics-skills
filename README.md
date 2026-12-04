# Theoretical Physics Skills

**A growing, open-source collection of skills for theoretical physics research.**

这是一个持续扩充的理论物理研究 skills 仓库，收录可复用的研究方法与实操指南，供研究者和 AI 助手按需使用。

## Skill catalog / 技能目录

| When you need to… | Read |
|---|---|
| Turn a physical intuition into a testable question | [Physics idea sharpener](skills/physics-idea-sharpener/SKILL.md) |
| Check the closest primary papers before starting a calculation | [HEP-th literature workflow](skills/hep-th-literature-workflow/SKILL.md) |
| Find why two calculations disagree | [Physics anomaly investigation](skills/physics-anomaly-investigation/SKILL.md) |
| Fix the physical question and falsifier before inspecting decisive results | [Physics pre-claim registration](skills/physics-preclaim-registration/SKILL.md) |
| Decide how far a result from a special case or finite scan extends | [Physics claim scope closure](skills/physics-claim-scope-closure/SKILL.md) |
| Leave a numerical result a collaborator can rerun | [Physics numerical evidence system](skills/physics-numerical-evidence-system/SKILL.md) |
| Make sure a figure supports the claim in its caption | [Physics publication figures](skills/physics-publication-figures/SKILL.md) |
| Trace the main claims of a draft back to their support | [Physics paper integrity gate](skills/physics-paper-integrity-gate/SKILL.md) |
| Decide when a good approximation will miss the requested observable | [Approximation validity: pendulum period vs. phase](skills/physics-deep-research/SKILL.md) |
| Borrow a solution from another field without borrowing the wrong interpretation | [Cross-field analogies: heat vs. probability](skills/scientific-discovery-governance/SKILL.md) |
| Tell whether redefining an observable changes the question | [Observable definitions: signed vs. unsigned magnetization](skills/scientific-observable-governance/SKILL.md) |
| Distinguish a drawing convention from a physical prediction | [Reading diagrams: one orbit, two axis scales](skills/physics-imageability-program/SKILL.md) |
| Turn a calculation into a readable first draft | [paper-writing-harness](skills/paper-writing-harness/SKILL.md) |
| Revise a paper when a claim changes scope | [research-paper-revision-workflows](skills/research-paper-revision-workflows/SKILL.md) |
| Test a Wolfram formula against an independent calculation | [physics-executable-formula-library](skills/physics-executable-formula-library/SKILL.md) |
| Recompute a research notebook from a fresh kernel | [mathematica-notebook-semantic-qa](skills/mathematica-notebook-semantic-qa/SKILL.md) |

Open the relevant `SKILL.md` yourself or give it to your research agent as task context. Load only the checks that could change the scientific decision. No agent runtime is required, and none of the skills certifies a scientific claim.

## A worked example: a conserved quantity is not necessarily the physical energy

The [harmonic-oscillator example](examples/oscillator/README.md) reproduces an exact finite-step invariant for velocity Verlet, tests it using two calculations, and rejects the claim of exact physical-energy conservation. It uses Python 3.9+ and the standard library only:

```sh
python3 examples/oscillator/check.py
python3 -B -m unittest discover -s tests -v
```

The [worked research review](examples/oscillator/research-review.md) uses the same example to frame the question, check what a citation can support, specify a figure, and narrow an overstated manuscript claim. The test command above also executes the examples printed in the approximation, cross-field analogy, observable, and diagram guides. Each example includes an inference that fails.

## From a calculation to a manuscript

The four writing and Mathematica guides share an avoided-crossing example. Run `wolframscript -file examples/two-level/check.wl` for the independent formula test, or open [gap.nb](examples/two-level/gap.nb) in Mathematica and evaluate it from a fresh kernel. The Python suite above does not run the Wolfram examples.

## Provenance and license

Prepared by Feiyu Deng with Hermes Agent assistance. The published skills are written for reuse without private research materials or runtime dependencies. The oscillator example is a teaching fixture. No third-party source code is bundled. [MIT license](LICENSE).
