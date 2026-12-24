"""Preflight for integer ADC sine captures before applying a spectral method."""
import math

import numpy as np

from .adc_transfer import code_density


def capture_quality(codes, bits, sample_rate, frequency, *, sample_indices=None):
    """Summarize rail occupancy, missing sample slots and record coherence.

    Indices, when supplied, are monotonically increasing acquisition counters.
    Coherence is indeterminate if a gap breaks uniform sampling.
    """
    if not (math.isfinite(sample_rate) and math.isfinite(frequency)
            and 0 < frequency < sample_rate / 2):
        raise ValueError("Expected a tone between DC and Nyquist")
    counts = code_density(codes, bits)["counts"]
    size = int(counts.sum())
    if size < 2:
        raise ValueError("Need at least two samples")

    missing = None
    if sample_indices is not None:
        indices = np.asarray(sample_indices)
        if indices.shape != (size,) or indices.dtype.kind not in "iu":
            raise ValueError("Expected one integer index per sample")
        if np.any(indices[1:] <= indices[:-1]):
            raise ValueError("Sample indices must increase strictly")
        # Convert before subtraction to avoid integer wraparound.
        missing = int(indices[-1]) - int(indices[0]) + 1 - size

    cycles = None if missing else size * (frequency / sample_rate)
    coherent = None
    if cycles is not None:
        nearest = round(cycles)
        coherent = bool(0 < nearest < size / 2 and
                        math.isclose(cycles, nearest, rel_tol=0, abs_tol=1e-9))
    return {
        "samples": size,
        "low_rail_samples": int(counts[0]),
        "high_rail_samples": int(counts[-1]),
        "unobserved_codes": int(np.count_nonzero(counts == 0)),
        "missing_samples": missing,
        "cycles_in_record": cycles,
        "coherent": coherent,
    }
