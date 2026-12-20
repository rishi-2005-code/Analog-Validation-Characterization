import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from analog_validation_study import characterize


class AdcArtifactTests(unittest.TestCase):
    def test_generated_samples_and_summary_agree(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with patch.object(characterize, "OUT", root):
                characterize.main()
            summary = json.loads((root / "summary.json").read_text())
            data = np.genfromtxt(root / "adc_samples.csv", delimiter=",", names=True)
            self.assertEqual(len(data), summary["adc_samples"])
            codes = data["code"]
            self.assertTrue(np.all(codes == np.floor(codes)))
            self.assertTrue(np.all((codes >= 0) & (codes < 2**summary["adc_bits"])))
            lsb = summary["adc_lsb_mV"] / 1000
            np.testing.assert_allclose(data["reconstructed_V"], (codes+.5)*lsb)
            self.assertLessEqual(np.max(abs(data["input_V"]-data["reconstructed_V"])),
                                 lsb/2 + 1e-12)
            self.assertAlmostEqual(summary["ideal_quantized_sine_enob_bits"],
                                   (summary["ideal_quantized_sine_sinad_dB"]-1.76)/6.02)
            with (root / "ldo_dc_sweep.csv").open(newline="") as handle:
                self.assertEqual(len(list(csv.DictReader(handle))),
                                 summary["ldo_operating_points"])
