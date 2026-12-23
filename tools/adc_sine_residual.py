"""Estimate SINAD from a known-frequency, uniformly sampled sine capture.

Requires NumPy. Residual includes distortion and noise; not a spectral test.
"""
import numpy as np

def sine_residual(samples, sample_rate, frequency):
    y = np.asarray(samples, dtype=float)
    if y.ndim != 1 or y.size < 8 or not np.all(np.isfinite(y)):
        raise ValueError("finite one-dimensional capture of at least eight samples required")
    if not np.isfinite(sample_rate) or not np.isfinite(frequency) or not 0 < frequency < sample_rate/2:
        raise ValueError("frequency must be between DC and Nyquist")
    t = np.arange(y.size) * (2*np.pi*frequency/sample_rate)
    design = np.column_stack((np.sin(t), np.cos(t), np.ones(y.size)))
    coef, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    if rank != 3:
        raise ValueError("degenerate fit")
    signal = np.mean((design[:,:2] @ coef[:2])**2)
    residual = np.mean((y-design @ coef)**2)
    if signal <= np.finfo(float).tiny:
        raise ValueError("no fitted signal")
    return float(10*np.log10(signal/residual)) if residual else float("inf")
