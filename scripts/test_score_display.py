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

class DailyNumberFormatTest(unittest.TestCase):
    def test_daily_precision(self):
        for metric,value,expected in [
            ('api_cost','0.0573','$0.06'),
            ('api_cost','5','$5.00'),
            ('elapsed_seconds','409.0','409'),
            ('ecpts','0.931','0.9'),
            ('pulse_judge_score','4.300','4.3'),
        ]:
            with self.subTest(metric=metric):
                self.assertEqual(display(metric,value,daily=True),expected)
    def test_unavailable_stays_unavailable(self):
        self.assertEqual(display('api_cost',None,daily=True),'unavailable')
