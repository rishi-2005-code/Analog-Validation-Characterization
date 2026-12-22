import unittest
import numpy as np
from analog_validation_study.adc_transfer import code_density

class TransferTests(unittest.TestCase):
    def test_uniform(self):
        np.testing.assert_array_equal(code_density([0,1,2,3]*5,2)["dnl_lsb"],0)
    def test_missing(self):
        r=code_density([0,0,1,3],2)
        np.testing.assert_array_equal(r["missing_codes"],[2])
        self.assertEqual(r["dnl_lsb"][2],-1)
    def test_bad_code(self):
        for x in ([4],[-1],[1.2],[]):
            with self.assertRaises(ValueError):
                code_density(x,2)
