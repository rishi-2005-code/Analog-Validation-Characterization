"""Histogram-based DNL for uniformly distributed input stimuli."""
import numpy as np

def code_density(codes, bits):
    if isinstance(bits,bool) or not isinstance(bits,int) or not 1<=bits<=16:
        raise ValueError("bits must be an integer from 1 to 16")
    a=np.asarray(codes)
    levels=2**bits
    if a.ndim!=1 or not a.size or a.dtype.kind not in "iu" or np.any(a<0) or np.any(a>=levels):
        raise ValueError("Expected nonempty integer ADC codes in range")
    counts=np.bincount(a.astype(np.int64),minlength=levels)
    dnl=counts/(a.size/levels)-1
    return {"counts":counts,"dnl_lsb":dnl,"missing_codes":np.flatnonzero(counts==0)}
