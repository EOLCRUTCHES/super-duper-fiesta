import unittest
from triage import evaluate, select


class ReviewTests(unittest.TestCase):
    def test_highest_first_with_stable_ties(self):
        self.assertEqual(select([1, 5, 5, 6], 2).tolist(), [3, 1])

    def test_invalid_capacity(self):
        for k in (0, -1, 4):
            with self.assertRaises(ValueError):
                select([1, 2, 3], k)

    def test_holdout_and_capacity(self):
        rows = list(evaluate())
        self.assertEqual([r[0] for r in rows], [9, 10, 11, 12])
        for _, total, old, model in rows:
            for found in (old, model):
                self.assertTrue(0 <= found <= min(total, 25))

    def test_full_review_recovers_every_exception(self):
        for _, total, old, model in evaluate(500):
            self.assertEqual((old, model), (total, total))
