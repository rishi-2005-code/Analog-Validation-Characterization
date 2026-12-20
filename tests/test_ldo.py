import unittest
import numpy as np
from analog_validation_study.characterize import ldo


class LdoRegressionTests(unittest.TestCase):
    def test_regulated_line_and_load_slopes(self):
        self.assertAlmostEqual(float(ldo(5.5, .1)-ldo(4., .1)), .0015)
        self.assertAlmostEqual(float(ldo(5., .2)-ldo(5., .01)), -.0095)

    def test_dropout_tracks_input_headroom(self):
        current = .2
        vin = np.array([3., 3.1, 3.2])
        np.testing.assert_allclose(ldo(vin, current), vin - (.1 + .4*current))

    def test_transition_is_continuous(self):
        current = .1
        # Solve regulated output = input minus headroom.
        knee = (3.3 - .005 - .05*current + .1 + .4*current) / .999
        left, right = ldo(np.array([knee-1e-6, knee+1e-6]), current)
        self.assertLess(abs(right-left), 2e-6)

    def test_vectorized_sweep_respects_supply(self):
        vin = np.linspace(3, 5.5, 51)[:, None]
        load = np.linspace(.01, .2, 20)[None, :]
        result = ldo(vin, load)
        self.assertEqual(result.shape, (51, 20))
        self.assertTrue(np.all(result <= vin))
        self.assertTrue(np.all(np.diff(result, axis=1) <= 1e-12))
