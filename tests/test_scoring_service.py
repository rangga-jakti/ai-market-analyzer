import unittest
from services.scoring_service import ScoringService

class ScoringServiceTests(unittest.TestCase):
    def setUp(self): self.service=ScoringService()
    def test_empty_data_scores_zero(self):
        self.assertEqual(self.service.calculate_score([]), {"score":0,"breakdown":{}})
    def test_steady_high_interest_scores_high(self):
        result=self.service.calculate_score([{"value":80} for _ in range(28)])
        self.assertGreaterEqual(result["score"],70)
        self.assertEqual(result["breakdown"]["average_interest"],80)
    def test_rising_trend_beats_falling_trend(self):
        rising=[{"value":20} for _ in range(14)]+[{"value":80} for _ in range(14)]
        falling=list(reversed(rising))
        self.assertGreater(self.service.calculate_score(rising)["score"],self.service.calculate_score(falling)["score"])
    def test_labels(self):
        self.assertIn("Tinggi",self.service.get_score_label(80))
        self.assertIn("Rendah",self.service.get_score_label(10))
if __name__=="__main__": unittest.main()
