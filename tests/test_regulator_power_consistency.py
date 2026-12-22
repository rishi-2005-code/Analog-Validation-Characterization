import unittest
from analog_validation_study.ldo_efficiency import efficiency
from analog_validation_study.ldo_thermal import thermal_estimate

class PowerConsistencyTests(unittest.TestCase):
    def test_sweep(self):
        for vin in (3.3,4,5):
            for load in (0,.01,.2):
                with self.subTest(vin=vin,load=load):
                    power=efficiency(vin,3.3,load,.001)
                    heat=thermal_estimate(vin,3.3,load,.001,25,50)
                    self.assertAlmostEqual(power["loss_w"],heat["loss_w"])
                    self.assertAlmostEqual(heat["junction_c"],25+50*power["loss_w"])
