import unittest

import prose_lint as pl

FLAT = "He ran it. He checked it. He sat and waited and looked. She came. She sat. He spoke. He left. She stayed. He slept. She woke."
VARIED = "The run failed twice. Nobody had slept. Cold crept up from the deck. He gave it an hour. Outside, nothing moved."


class LintTests(unittest.TestCase):
    def test_flat_prose_warns(self):
        found = [w for w, _, _ in pl.warnings(pl.measure(FLAT, set()), None)]
        self.assertIn("sentences opening with a person", found)
        self.assertIn("such openers within 10 sentences", found)

    def test_varied_prose_passes(self):
        self.assertEqual(pl.warnings(pl.measure(VARIED, set()), None), [])

    def test_body_told_feeling_warns(self):
        text = "Her throat tightened. The pump ran. His stomach dropped. Ruth held her breath. Snow fell."
        found = {w: p for w, _, p in pl.warnings(pl.measure(text, set()), None)}
        self.assertEqual(len(found["feeling told through the body"]), 3)

    def test_trailing_ing_warns(self):
        text = ("The pumps stopped, leaving the deck silent. The light faded, slowly turning red. "
                "The crew waited, watching the gauge. Frost formed.")
        found = {w: p for w, _, p in pl.warnings(pl.measure(text, set()), None)}
        self.assertEqual(len(found["sentences ending on an '-ing' clause"]), 3)

    def test_ordinary_body_and_ing_words_pass(self):
        text = ("He cleared his throat. The pulse left the ship. We tried, during the morning. "
                "It was red, nothing more. They left, including the cook.")
        m = pl.measure(text, set())
        self.assertEqual((m["body_text"], m["ing_text"]), ([], []))

    def test_approved_samples_raise_the_bar(self):
        text = "Her throat tightened. His stomach dropped. Ruth held her breath. Snow fell."
        m = pl.measure(text, set())
        self.assertNotIn("feeling told through the body", [w for w, _, _ in pl.warnings(m, m)])

    def test_names_dialogue_and_tags(self):
        m = pl.measure('Dele sat.\n\n"He did it," said Ruth.\n\n*A thought.*', {"dele"})
        self.assertEqual((m["sentences"], m["person"]), (1, 1.0))

    def test_reads_approved_passages_only(self):
        voice = "> not this\n\n## Approved passages\n\n> The pulse left.\n\n## Influences\n> nor this"
        self.assertEqual(pl.approved(voice).strip(), "The pulse left.")


if __name__ == "__main__":
    unittest.main()
