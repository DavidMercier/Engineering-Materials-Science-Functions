"""Hirsch average for matrix/reinforcement composites."""

import numpy as np


def HirschAverage(propM=100, propF=400, volumeFraction=0.3, couplingFactor=0.4, *args):
    """Return Hirsch estimate: x*Voigt + (1-x)*Reuss."""
    del args
    if not np.isscalar(propM) or not np.isfinite(propM) or propM <= 0:
        raise ValueError("propM must be a positive finite scalar.")
    if not np.isscalar(propF) or not np.isfinite(propF) or propF <= 0:
        raise ValueError("propF must be a positive finite scalar.")
    if not np.isscalar(couplingFactor) or not np.isfinite(couplingFactor) or couplingFactor < 0 or couplingFactor > 1:
        raise ValueError("couplingFactor must be a finite scalar in [0, 1].")
    volumeFraction = np.asarray(volumeFraction, dtype=float)
    if np.any(~np.isfinite(volumeFraction)) or np.any(volumeFraction < 0) or np.any(volumeFraction > 1):
        raise ValueError("volumeFraction must contain finite values in [0, 1].")
    voigt = volumeFraction * propF + (1 - volumeFraction) * propM
    reuss = 1 / (volumeFraction / propF + (1 - volumeFraction) / propM)
    return couplingFactor * voigt + (1 - couplingFactor) * reuss
