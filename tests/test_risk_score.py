import unittest
from backend.services.risk_score import calculate_risk_score

class RiskScoreTests(unittest.TestCase):
    def test_risk_for_point_eight(self):
        self.assertEqual(calculate_risk_score(0.8), 20.0)
    def test_invalid_probability(self):
        with self.assertRaises(ValueError):
            calculate_risk_score(1.2)

if __name__ == "__main__":
    unittest.main()
