import unittest
from option_pricer import EuropeanOption 

class TestEuropeanOption(unittest.TestCase):
    
    def setUp(self):

        self.call = EuropeanOption(100, 100, 1, 0.05, 0.2, "call")
        self.put = EuropeanOption(100, 100, 1, 0.05, 0.2, "put")

    def test_price(self):
        
        self.assertAlmostEqual(self.call.price(), 10.45, places=2)
        self.assertAlmostEqual(self.put.price(), 5.57, places=2)

    def test_delta(self):
       
        self.assertAlmostEqual(self.call.delta(), 0.6368, places=4)
        
        self.assertAlmostEqual(self.put.delta(), -0.3632, places=4)

    def test_gamma(self):
        
        self.assertAlmostEqual(self.call.gamma(), 0.0188, places=4)
        self.assertAlmostEqual(self.put.gamma(), 0.0188, places=4)

    def test_vega(self):
        
        self.assertAlmostEqual(self.call.vega(), 0.3752, places=4)

    def test_theta(self):
        
        self.assertAlmostEqual(self.call.theta(), -0.01757, places=4)

if __name__ == '__main__':
    print("Running EuropeanOption tests...")
    unittest.main()