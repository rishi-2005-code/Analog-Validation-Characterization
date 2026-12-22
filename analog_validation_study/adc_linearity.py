"""Endpoint-fit INL/DNL from measured or modeled transition thresholds."""
import numpy as np

def endpoint_linearity(transitions):
    t=np.asarray(transitions,dtype=float)
    if t.ndim!=1 or len(t)<3 or not np.all(np.isfinite(t)) or np.any(np.diff(t)<=0):
        raise ValueError("Expected at least three strictly increasing finite transitions")
    lsb=(t[-1]-t[0])/(len(t)-1)
    ideal=t[0]+lsb*np.arange(len(t))
    return {"endpoint_lsb_V":float(lsb),"inl_lsb":(t-ideal)/lsb,"dnl_lsb":np.diff(t)/lsb-1}
