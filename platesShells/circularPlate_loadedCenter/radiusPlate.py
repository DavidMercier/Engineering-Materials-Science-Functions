"""Radius of a center-loaded circular plate from its load-deflection relation."""

import numpy as np


def radiusPlate(
    E_plate=80.0,
    t_plate=1.0,
    nu_plate=0.3,
    load_Plate=1.0,
    disp=1.0,
):
    """Return radius in microns for load in mN and other lengths in microns."""
    value = (
        (16 * E_plate * t_plate**3 * disp) / (12 * (1 - nu_plate**2))
        + (191 * E_plate * t_plate * np.asarray(disp) ** 3) / 648
    )
    return np.sqrt((np.pi / load_Plate) * value)
