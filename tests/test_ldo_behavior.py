import unittest
import numpy as np
from analog_validation_study.characterize import ldo

class LdoBehavior(unittest.TestCase):
    def test_line_regulation(self):
        self.assertAlmostEqual(float(ldo(5.5,.1)-ldo(4,.1)), .0015)

    def test_dropout_ceiling(self):
        self.assertAlmostEqual(float(ldo(3,.2)), 2.82)

    def test_vectorized_load_sweep(self):
        loads = np.linspace(.01,.2,20)
        self.assertTrue(np.all(np.diff(ldo(5,loads)) <= 0))
        np.testing.assert_allclose(ldo(5,loads), 3.3-.05*loads)
