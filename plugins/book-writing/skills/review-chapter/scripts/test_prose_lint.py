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

    def test_names_dialogue_and_tags(self):
        m = pl.measure('Dele sat.\n\n"He did it," said Ruth.\n\n*A thought.*', {"dele"})
        self.assertEqual((m["sentences"], m["person"]), (1, 1.0))

    def test_reads_approved_passages_only(self):
        voice = "> not this\n\n## Approved passages\n\n> The pulse left.\n\n## Influences\n> nor this"
        self.assertEqual(pl.approved(voice).strip(), "The pulse left.")


if __name__ == "__main__":
    unittest.main()
