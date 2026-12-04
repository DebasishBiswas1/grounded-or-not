import unittest

from examples import CASES, REFERENCE
from grounded_check import check


class GroundedCheckTests(unittest.TestCase):
    def test_three_examples_cover_expected_verdicts(self):
        expected = {"supported": "supported", "unsupported": "unsupported", "in_between": "partially_supported"}
        for name, verdict in expected.items():
            with self.subTest(name=name):
                self.assertEqual(check(REFERENCE, CASES[name])[0].verdict, verdict)

    def test_checks_each_sentence_and_exposes_unmatched_terms(self):
        results = check(REFERENCE, "Unused items may be returned within 30 days. Free shipping is guaranteed worldwide.")
        self.assertEqual([r.verdict for r in results], ["supported", "unsupported"])
        self.assertIn("worldwide", results[1].missing)


if __name__ == "__main__":
    unittest.main()
