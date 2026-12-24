import json
import unittest

import numpy as np

from analog_validation_study.adc_capture import capture_quality


class CaptureQualityTests(unittest.TestCase):
    def test_uniform_sine_and_rail_hits(self):
        phase = 2 * np.pi * 3 * np.arange(64) / 64
        wave = 128 + 80 * np.sin(phase)
        clean = capture_quality(wave.astype(int), 8, 64, 3)
        self.assertTrue(clean["coherent"])
        self.assertEqual(clean["cycles_in_record"], 3)
        self.assertIsNone(clean["missing_samples"])
        self.assertEqual(clean["low_rail_samples"] + clean["high_rail_samples"], 0)
        clipped = np.clip(2 * wave - 128, 0, 255).astype(int)
        result = capture_quality(clipped, 8, 64, 3)
        self.assertGreater(result["high_rail_samples"], 0)
        self.assertGreater(result["low_rail_samples"], 0)
        json.dumps(result, allow_nan=False)

    def test_gaps_are_distinct_from_unobserved_codes(self):
        result = capture_quality([0, 1, 1, 3], 2, 4, 1, sample_indices=[7, 8, 11, 12])
        self.assertEqual(result["missing_samples"], 2)
        self.assertEqual(result["unobserved_codes"], 1)
        self.assertIsNone(result["coherent"])
        self.assertIsNone(result["cycles_in_record"])

    def test_fractional_cycles_and_bad_counters(self):
        codes = [0, 1, 2, 3]
        result = capture_quality(codes, 2, 4, 1.25, sample_indices=range(4))
        self.assertFalse(result["coherent"])
        self.assertEqual(result["missing_samples"], 0)
        for indices in ([1, 2], [1, 2, 2, 3], [4, 3, 2, 1], [0., 1., 2., 3.]):
            with self.assertRaises(ValueError):
                capture_quality(codes, 2, 4, 1, sample_indices=indices)
        for tone in (0, 2, float("nan")):
            with self.assertRaises(ValueError):
                capture_quality(codes, 2, 4, tone)
