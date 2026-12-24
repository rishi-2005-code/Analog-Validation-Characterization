"""First-order thermal estimates for a specified board and ambient condition."""
import math


def thermal_estimate(vin, vout, load_a, ground_a, ambient_c, theta_ja):
    values = (vin, vout, load_a, ground_a, ambient_c, theta_ja)
    if (not all(map(math.isfinite, values)) or not 0 <= vout <= vin
            or min(load_a, ground_a, theta_ja) < 0):
        raise ValueError("Invalid LDO operating point")
    loss = (vin - vout) * load_a + vin * ground_a
    junction = ambient_c + theta_ja * loss
    if not math.isfinite(loss) or not math.isfinite(junction):
        raise ValueError("Thermal result outside floating-point range")
    return {"loss_w": loss, "junction_c": junction}


def thermal_load_limit(vin, vout, ground_a, ambient_c, theta_ja, max_junction_c):
    """Solve the steady-state thermal model for load (A) at fixed voltages.

    Requires positive voltage drop and thermal resistance for a unique limit.
    A negative budget means even the unloaded regulator exceeds the target.
    """
    idle = thermal_estimate(vin, vout, 0, ground_a, ambient_c, theta_ja)
    if vin == vout or not theta_ja or not math.isfinite(max_junction_c):
        raise ValueError("Need positive drop, positive theta_ja and finite target")
    headroom = max_junction_c - idle["junction_c"]
    if headroom < 0:
        raise ValueError("No feasible load at this ambient and ground current")
    limit = headroom / theta_ja / (vin - vout)
    if not math.isfinite(limit):
        raise ValueError("Thermal load outside floating-point range")
    return limit
