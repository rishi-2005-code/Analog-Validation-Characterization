import unittest
import numpy as np
from analog_validation_study.adc_linearity import endpoint_linearity

class LinearityTests(unittest.TestCase):
    def test_ideal(self):
        r=endpoint_linearity([1,2,3,4])
        np.testing.assert_allclose(r["inl_lsb"],0)
        np.testing.assert_allclose(r["dnl_lsb"],0)
    def test_nonuniform(self):
        r=endpoint_linearity([0,1.5,2])
        np.testing.assert_allclose(r["dnl_lsb"],[.5,-.5])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            endpoint_linearity([0,1,1])
