"""Endpoint-fit INL/DNL from measured or modeled transition thresholds."""
import numpy as np

def endpoint_linearity(transitions):
    t=np.asarray(transitions,dtype=float)
    if t.ndim!=1 or len(t)<3 or not np.all(np.isfinite(t)) or np.any(t[1:]<=t[:-1]):
        raise ValueError("Expected at least three strictly increasing finite transitions")
    with np.errstate(over='ignore', under='ignore', invalid='ignore'):
        lsb=(t[-1]-t[0])/(len(t)-1)
    if not np.isfinite(lsb) or lsb<=0:
        raise ValueError("Endpoint LSB outside numerical range")
    relative=(t-t[0])/lsb
    return {"endpoint_lsb_V":float(lsb),"inl_lsb":relative-np.arange(len(t)),"dnl_lsb":np.diff(t)/lsb-1}
