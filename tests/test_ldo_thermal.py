import unittest
from analog_validation_study.ldo_thermal import thermal_estimate

class ThermalTests(unittest.TestCase):
    def test_loss(self):
        r=thermal_estimate(5,3.3,.1,.001,25,50)
        self.assertAlmostEqual(r["loss_w"],.175)
        self.assertAlmostEqual(r["junction_c"],33.75)
    def test_reverse_voltage(self):
        with self.assertRaises(ValueError):
            thermal_estimate(3,5,.1,0,25,50)
