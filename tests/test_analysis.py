import unittest
from src.analyze import read_data, analyze
class TestAnalysis(unittest.TestCase):
    def test_baseline(self):
        r=analyze(read_data())
        self.assertEqual((r['rows'],r['stores'],r['quarters']),(240,30,8))
        self.assertAlmostEqual(r['revenue'],20563645.20,places=2)
        self.assertAlmostEqual(r['operating_profit'],2792944.57,places=2)
        self.assertAlmostEqual(r['theoretical_savings_total'],775932.73,places=2)
        self.assertEqual(r['loss_making_store_quarters'],17)
    def test_duplicate_rejected(self):
        rows=read_data()
        with self.assertRaises(ValueError): analyze(rows+[rows[0]])
if __name__=='__main__': unittest.main()
