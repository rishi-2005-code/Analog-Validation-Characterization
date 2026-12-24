import unittest

from analog_validation_study.ldo_thermal import thermal_estimate, thermal_load_limit


class ThermalLoadLimitTests(unittest.TestCase):
    def test_limit_inverts_the_forward_model(self):
        for vin, ground in [(5, 0.001), (4, 0), (5.5, 0.002)]:
            limit = thermal_load_limit(vin, 3.3, ground, 30, 50, 90)
            result = thermal_estimate(vin, 3.3, limit, ground, 30, 50)
            self.assertAlmostEqual(result["junction_c"], 90)
            self.assertGreater(thermal_estimate(vin, 3.3, limit + .01, ground, 30, 50)["junction_c"], 90)

    def test_idle_boundary_and_infeasible_target(self):
        self.assertEqual(thermal_load_limit(5, 3, .01, 25, 20, 26), 0)
        with self.assertRaises(ValueError):
            thermal_load_limit(5, 3, .01, 25, 20, 25)

    def test_underdetermined_and_overflow_cases(self):
        for vin, theta in [(3, 10), (5, 0)]:
            with self.assertRaises(ValueError):
                thermal_load_limit(vin, 3, 0, 25, theta, 80)
        with self.assertRaises(ValueError):
            thermal_estimate(5, 3, 10, 0, 25, 1e308)
