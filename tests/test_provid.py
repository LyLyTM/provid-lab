import unittest
from fractions import Fraction as F
from provid_lab import *


class TestProvid(unittest.TestCase):
    def test_cells(self):
        self.assertEqual(cells(), 12)

    def test_balanced_cell(self):
        self.assertEqual(balanced_cell_size(), 15)

    def test_per_model_domain(self):
        self.assertEqual(F(VIDEOS, MODELS), 60)
        self.assertEqual(F(VIDEOS, DOMAINS), 45)

    def test_issues_per_video(self):
        self.assertEqual(issues_per_video_lower(), F(10, 3))

    def test_issues_per_cell(self):
        self.assertEqual(issues_per_cell_lower(), 50)

    def test_train_ratio(self):
        self.assertEqual(train_to_bench_lower(), F(50, 3))

    def test_human_gap(self):
        self.assertEqual(human_gap(), F(43, 200))

    def test_gain_ratio(self):
        self.assertEqual(gain_ratio(), F(519, 136))

    def test_baseline_cap_relative_f1(self):
        self.assertEqual(baseline_cap_relative(F1_GAIN), F(2000, 2519))

    def test_baseline_cap_points_f1(self):
        self.assertEqual(baseline_cap_points(F1_GAIN), F(1481, 2000))

    def test_baseline_caps_mscore(self):
        self.assertEqual(baseline_cap_relative(MSCORE_GAIN), F(250, 267))
        self.assertEqual(baseline_cap_points(MSCORE_GAIN), F(233, 250))

    def test_rounding_precision_mismatch(self):
        lo1, hi1 = rounding_interval(F1_GAIN, 2)
        lo2, hi2 = rounding_interval(MSCORE_GAIN, 1)
        self.assertEqual(hi1 - lo1, F(1, 10000))
        self.assertEqual(hi2 - lo2, F(1, 1000))
        self.assertEqual((hi2 - lo2) / (hi1 - lo1), 10)


if __name__ == "__main__":
    unittest.main()
