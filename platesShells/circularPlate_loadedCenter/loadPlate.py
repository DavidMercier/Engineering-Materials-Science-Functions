"""Load-deflection relation for a large-deflection circular plate."""

import numpy as np


def loadPlate(E_plate=80.0, t_plate=1.0, nu_plate=0.3, r_Plate=1.0, disp=1.0):
    """Return applied load in mN for inputs in GPa and microns."""
    return (np.pi / r_Plate**2) * (
        (16 * E_plate * t_plate**3 * disp) / (12 * (1 - nu_plate**2))
        + (191 * E_plate * t_plate * disp**3) / 648
    )
