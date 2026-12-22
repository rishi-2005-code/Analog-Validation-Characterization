import unittest
from analog_validation_study.ldo_efficiency import efficiency

class EfficiencyTests(unittest.TestCase):
    def test_power_balance(self):
        r=efficiency(5,3.3,.2,.001)
        self.assertAlmostEqual(r["input_w"],r["output_w"]+r["loss_w"])
        self.assertGreater(r["efficiency"],0)
        self.assertLess(r["efficiency"],1)
    def test_zero_current(self):
        self.assertIsNone(efficiency(5,3.3,0,0)["efficiency"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            efficiency(0,0,1,0)
