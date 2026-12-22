"""First-order thermal estimate; not a substitute for board measurements."""
import math

def thermal_estimate(vin, vout, load_a, ground_a, ambient_c, theta_ja):
    values=(vin,vout,load_a,ground_a,ambient_c,theta_ja)
    if not all(map(math.isfinite,values)) or not 0<=vout<=vin or min(load_a,ground_a,theta_ja)<0:
        raise ValueError("Invalid LDO operating point")
    loss=(vin-vout)*load_a+vin*ground_a
    return {"loss_w":loss,"junction_c":ambient_c+theta_ja*loss}
