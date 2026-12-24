"""DC power balance for a positive linear regulator."""
import math


def efficiency(vin, vout, load_a, ground_a):
    if (not all(map(math.isfinite, (vin, vout, load_a, ground_a)))
            or vin <= 0 or not 0 <= vout <= vin or min(load_a, ground_a) < 0):
        raise ValueError("Invalid DC operating point")
    # Keep the ground path separate. Subtracting nearly equal total powers
    # can erase quiescent dissipation near unity voltage transfer.
    ground_w = vin * ground_a
    loss = (vin - vout) * load_a + ground_w
    pin = vin * load_a + ground_w
    pout = vout * load_a
    if not all(map(math.isfinite, (pin, pout, loss))):
        raise ValueError("Power outside floating-point range")
    if pin == 0 and (load_a or ground_a):
        raise ValueError("Input power below floating-point range")
    return {"input_w": pin, "output_w": pout, "loss_w": loss,
            "efficiency": pout / pin if pin else None}
