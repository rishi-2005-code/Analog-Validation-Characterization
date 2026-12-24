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

    def test_ground_loss_survives_small_current_at_unity_voltage(self):
        result = efficiency(5, 5, 1, 1e-18)
        self.assertEqual(result["loss_w"], 5 * 1e-18)

    def test_no_load_with_ground_current(self):
        result = efficiency(5, 3.3, 0, 0.001)
        self.assertEqual(result["efficiency"], 0)
        self.assertEqual(result["input_w"], result["loss_w"])

    def test_invalid_power_is_not_silently_reported_as_no_load(self):
        for v, current in ((1e308, 10), (1e-300, 1e-300)):
            with self.assertRaises(ValueError):
                efficiency(v, v, current, 0)
