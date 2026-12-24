"""Exercise the fit under the standard tests/ discovery command."""
import unittest

import numpy as np

from tools.adc_sine_residual import sine_residual


class SineFitTests(unittest.TestCase):
    def test_dc_or_unrelated_tone_cannot_supply_the_requested_signal(self):
        t = np.arange(100) * 2 * np.pi / 100
        for data in (np.zeros(100), np.full(100, 3), np.sin(9 * t)):
            with self.assertRaises(ValueError):
                sine_residual(data, 100, 5)

    def test_units_and_phase_preserve_distortion_ratio(self):
        t = 2 * np.pi * np.arange(512) * 7 / 512
        wave = 0.7 + np.cos(t + 0.3) + .01 * np.sin(2 * t)
        for scale in (1e-200, 1, 1e200):
            with self.subTest(scale=scale):
                self.assertAlmostEqual(sine_residual(scale * wave, 512, 7), 40, places=8)

    def test_frequency_ratio_is_formed_before_radians_conversion(self):
        t = 2 * np.pi * np.arange(100) * 0.3
        wave = np.cos(t) + .1 * np.sin(2 * t)
        self.assertAlmostEqual(sine_residual(wave, 1e308, 3e307), 20, places=8)
