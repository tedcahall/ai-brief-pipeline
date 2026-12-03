import unittest
from summary_metrics import display

class ScoreDisplayTest(unittest.TestCase):
    def test_daily_sum_is_integer(self):
        self.assertEqual(display('consensus_score','66.000'),'66')
    def test_statistics_keep_precision(self):
        self.assertEqual(display('consensus_score','66.125',aggregate=True),'66.125')
        self.assertEqual(display('pulse_judge_score','3.5'),'3.500')
    def test_fractional_daily_score_is_not_silently_rounded(self):
        with self.assertRaises(ValueError):display('consensus_score','66.5')
