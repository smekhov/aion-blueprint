import tempfile
import unittest
from pathlib import Path

import baseline as b

HERE = Path(__file__).resolve().parent


class Baseline(unittest.TestCase):
    def test_published_numbers(self):
        r = b.report(b.load(HERE / "my-decisions.csv"))
        self.assertEqual((r["cases"], r["right"], r["baseline_right"]), (274, 249, 253))
        self.assertEqual((r["objections"], r["objections_caught"], r["false_alarms"]), (21, 10, 14))
        self.assertEqual([(x["cases"], x["right"]) for x in r["by_confidence"]], [(62, 62), (189, 178), (23, 9)])
        self.assertFalse(r["passed"])

    def test_good_predictor_passes(self):
        rows = [("yes", "yes", None)] * 20 + [("no", "no", None)] * 15
        self.assertTrue(b.report(rows)["passed"])

    def test_always_yes_never_passes(self):
        rows = [("yes", "yes", None)] * 95 + [("yes", "no", None)] * 12
        r = b.report(rows)
        self.assertEqual(r["accuracy"], r["baseline_accuracy"])
        self.assertFalse(r["passed"])

    def test_tie_does_not_depend_on_row_order(self):
        rows = [("approve", "approve", None)] * 15 + [("revise", "revise", None)] * 6 + [("approve", "revise", None)] * 9
        for r in (rows, rows[::-1]):
            with self.assertRaises(ValueError):
                b.report(r)
        self.assertEqual(b.report(rows, "approve"), b.report(rows[::-1], "approve"))

    def test_ok_changes_what_counts_as_objection(self):
        rows = [("revise", "revise", None)] * 21 + [("approve", "approve", None)] * 9
        self.assertEqual(b.report(rows)["objections"], 9)
        self.assertEqual(b.report(rows, "approve")["objections"], 21)

    def test_sign_test(self):
        self.assertEqual(b.sign_test(0, 0), 1.0)
        self.assertAlmostEqual(b.sign_test(0, 5), 0.0625)
        self.assertEqual(b.sign_test(4, 4), 1.0)

    def test_bad_files(self):
        for text in ("a,b\n1,2\n", "predicted,actual\n", "predicted,actual\nyes,\n", "predicted,actual,confidence\ny,y,900\n",
                     "predicted,actual,actual\ny,n,y\n"):
            with tempfile.TemporaryDirectory() as d:
                p = Path(d) / "x.csv"
                p.write_text(text)
                with self.assertRaises(ValueError):
                    b.load(p)


if __name__ == "__main__":
    unittest.main()
