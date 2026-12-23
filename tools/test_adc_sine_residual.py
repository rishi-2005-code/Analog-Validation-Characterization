import unittest
import numpy as np
from adc_sine_residual import sine_residual

class ResidualTests(unittest.TestCase):
    def test_known_harmonic(self):
        t = 2*np.pi*np.arange(1000)*10/1000
        y = np.sin(t)+.01*np.sin(2*t)+.5
        self.assertAlmostEqual(sine_residual(y,1000,10),40,places=8)
    def test_invalid(self):
        for samples,fs,f in (([0]*9,100,0),([float("nan")]*9,100,10),([0]*9,100,50)):
            with self.assertRaises(ValueError):
                sine_residual(samples,fs,f)

if __name__ == "__main__":
    unittest.main()
