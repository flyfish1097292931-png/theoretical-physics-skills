"""Run the worked Python sessions as printed in the four research guides."""
import doctest
from pathlib import Path
import re
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"


class WorkedExamples(unittest.TestCase):
    def check_guide(self, name):
        path = SKILLS / name / "SKILL.md"
        self.assertTrue(path.is_file(), f"missing guide: {name}")
        blocks = re.findall(r"^```pycon\n(.*?)^```$", path.read_text(encoding="utf-8"), re.M | re.S)
        self.assertTrue(blocks, f"no runnable example in {name}")
        test = doctest.DocTestParser().get_doctest("\n\n".join(blocks), {}, name, str(path), 0)
        self.assertGreaterEqual(sum(bool(ex.want) for ex in test.examples), 2,
                                "include both a successful check and a limit on the inference")
        doctest.DocTestCase(test).runTest()

    def test_pendulum_period_and_phase(self):
        self.check_guide("physics-deep-research")

    def test_heat_and_probability(self):
        self.check_guide("scientific-discovery-governance")

    def test_signed_and_unsigned_magnetization(self):
        self.check_guide("scientific-observable-governance")

    def test_oscillator_axis_redraw(self):
        self.check_guide("physics-imageability-program")
