"""Guth-Gold spherical-particle reinforcement estimate."""

import numpy as np


def GuthGoldAverage(propM=100, volumeFraction=0.3, *args):
    """Return E_c from E_m using Guth-Gold relation."""
    del args
    if not np.isscalar(propM) or not np.isfinite(propM) or propM <= 0:
        raise ValueError("propM must be a positive finite scalar.")
    volumeFraction = np.asarray(volumeFraction, dtype=float)
    if np.any(~np.isfinite(volumeFraction)) or np.any(volumeFraction < 0) or np.any(volumeFraction > 1):
        raise ValueError("volumeFraction must contain finite values in [0, 1].")
    return propM * (1 + 2.5 * volumeFraction + 14.1 * volumeFraction**2)
