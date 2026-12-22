"""DC power balance for a positive linear regulator."""
import math

def efficiency(vin,vout,load_a,ground_a):
    if not all(map(math.isfinite,(vin,vout,load_a,ground_a))) or vin<=0 or not 0<=vout<=vin or min(load_a,ground_a)<0:
        raise ValueError("Invalid DC operating point")
    pin=vin*(load_a+ground_a)
    pout=vout*load_a
    return {"input_w":pin,"output_w":pout,"loss_w":pin-pout,
            "efficiency":pout/pin if pin else None}
