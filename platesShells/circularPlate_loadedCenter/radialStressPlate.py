"""Radial tensile stress for a center-loaded circular plate."""

import numpy as np


def radialStressPlate(E_plate=80.0, t_plate=1.0, r_Plate=1.0, disp=1.0):
    """Return surface radial stress in GPa; lengths are in microns."""
    alpha_timoshenko = 0.357
    beta_timoshenko = 2.198
    return (
        alpha_timoshenko * E_plate * (np.asarray(disp) / r_Plate) ** 2
        + beta_timoshenko * E_plate * t_plate * (np.asarray(disp) / r_Plate**2)
    )
