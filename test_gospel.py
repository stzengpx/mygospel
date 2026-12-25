"""檢查故事順序、身分延續，以及 README 的範例。"""

import re
import unittest
from pathlib import Path

from gospel import Human, Logos, Stage


class GospelTest(unittest.TestCase):
    def setUp(self):
        self.logos = Logos()
        self.divinity = self.logos.divine_nature
        self.jesus = self.logos.become_flesh()

    def test_identity_and_nail_marks(self):
        self.assertIs(self.jesus, self.logos)
        human = self.jesus.human_nature
        self.jesus.die()
        self.assertFalse(human.alive)
        risen = self.jesus.resurrect()
        self.assertIs(risen, self.logos)
        self.assertTrue(human.alive and human.nail_marks and human.glorified)
        risen.ascend()
        self.assertEqual(risen.stage, Stage.ASCENDED)
        self.assertIs(risen.divine_nature, self.divinity)
        self.assertIs(risen.human_nature, human)

    def test_order(self):
        for action in (self.jesus.become_flesh, self.jesus.resurrect,
                       self.jesus.ascend):
            with self.subTest(action=action), self.assertRaises(ValueError):
                action()

    def test_miracles(self):
        jesus = self.jesus
        self.assertEqual(jesus.turn_water_into_wine(), "酒")
        self.assertEqual(jesus.calm_the_storm(), "風平浪靜")
        self.assertEqual(jesus.feed_five_thousand()["baskets"], 12)
        self.assertEqual(jesus.walk_on_water(), "在海面上走")
        patient = Human("病人", sick=True)
        jesus.heal(patient)
        self.assertFalse(patient.sick)
        man = Human("生來瞎眼的人", blind=True)
        jesus.open_blind_eyes(man)
        self.assertFalse(man.blind)
        lazarus = Human("拉撒路", alive=False)
        jesus.weep()
        self.assertTrue(jesus.human_nature.has_wept)
        jesus.raise_the_dead(lazarus)
        self.assertTrue(lazarus.alive)

    def test_response(self):
        for believes in (False, True):
            person = Human("我", believes=believes)
            self.jesus.receive(person)
            self.assertEqual(person.child_of_god, believes)
            self.assertEqual(person.eternal_life, believes)

    def test_readme_matches_implementation(self):
        import inspect
        from textwrap import dedent

        readme = Path(__file__).with_name("README.md").read_text("utf-8")
        snippets = re.findall(r"```python\n(.*?)```", readme, re.DOTALL)
        self.assertEqual(len(snippets), 9)
        source = inspect.getsource(Logos.become_flesh)
        self.assertEqual(snippets[1], dedent(source))


if __name__ == "__main__":
    unittest.main()
