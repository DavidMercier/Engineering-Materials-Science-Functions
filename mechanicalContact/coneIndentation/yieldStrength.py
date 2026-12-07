"""Estimate yield strength from hardness using the indentation model."""

import numpy as np
import warnings


def yieldStrength(E=None, nu=None, beta=None, H=None, *args):
    """Return yield strength Y in GPa; E and H are in GPa, beta in degrees."""
    if E is None and nu is None and beta is None and H is None:
        E, nu, beta, H = 70.5, 0.18, 19.7, 10.0
    elif any(value is None for value in (E, nu, beta, H)):
        raise TypeError("E, nu, beta, and H must be supplied together")

    if nu <= 0 or nu > 0.5:
        warnings.warn("Wrong input for the Poisson's coefficient...", RuntimeWarning)

    Er = E / (1 - nu**2)
    tan_beta = np.tan(np.deg2rad(beta))
    with np.errstate(divide="ignore", invalid="ignore"):
        return Er * (tan_beta / (6.57 - 0.054864 * beta)) * np.arctanh(
            (1 / Er) * ((2 * H) / tan_beta)
        )
