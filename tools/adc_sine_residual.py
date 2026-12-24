"""Estimate SINAD from a known-frequency, uniformly sampled sine capture.

The least-squares residual includes distortion and noise. Requires NumPy.
"""
import numpy as np


def sine_residual(samples, sample_rate, frequency):
    y = np.asarray(samples, dtype=float)
    if y.ndim != 1 or y.size < 8 or not np.all(np.isfinite(y)):
        raise ValueError("finite one-dimensional capture of at least eight samples required")
    if not np.isfinite(sample_rate) or not np.isfinite(frequency) or not 0 < frequency < sample_rate / 2:
        raise ValueError("frequency must be between DC and Nyquist")
    if y.min() == y.max():
        raise ValueError("constant capture has no fitted signal")

    # Remove a reference level before fitting, without risking overflow
    # for opposite-sign extremes. Scaling cancels in the final power ratio.
    y = y / np.max(np.abs(y))
    y = y - y[0]
    y = y / np.max(np.abs(y))
    phase = np.arange(y.size) * (2 * np.pi * (frequency / sample_rate))
    design = np.column_stack((np.sin(phase), np.cos(phase), np.ones(y.size)))
    coef, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    if rank != 3:
        raise ValueError("degenerate fit")
    signal = np.linalg.norm(design[:, :2] @ coef[:2])
    residual = np.linalg.norm(y - design @ coef)
    if signal <= np.finfo(float).eps * max(design.shape) * np.linalg.norm(y):
        raise ValueError("no resolvable fitted signal")
    if residual == 0:
        return float("inf")
    return float(20 * (np.log10(signal) - np.log10(residual)))
