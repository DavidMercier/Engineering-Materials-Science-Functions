"""Halpin–Tsai average for a matrix and reinforcement."""

import numpy as np


def HalpinTsaiAverage(propM=100, propF=400, volumeFraction=0.3, shapeRatio=1, *args):
    """Return the Halpin–Tsai property average in the input property units."""
    del args
    if not np.isscalar(propM) or not np.isfinite(propM) or propM <= 0:
        raise ValueError("propM must be a positive finite scalar.")
    if not np.isscalar(propF) or not np.isfinite(propF) or propF <= 0:
        raise ValueError("propF must be a positive finite scalar.")
    if not np.isscalar(shapeRatio) or not np.isfinite(shapeRatio) or shapeRatio <= 0:
        raise ValueError("shapeRatio must be a positive finite scalar.")
    volumeFraction = np.asarray(volumeFraction, dtype=float)
    if np.any(~np.isfinite(volumeFraction)) or np.any(volumeFraction < 0) or np.any(volumeFraction > 1):
        raise ValueError("volumeFraction must contain finite values in [0, 1].")
    q = ((propF / propM) - 1) / ((propF / propM) + 2 * shapeRatio)
    return propM * (1 + 2 * shapeRatio * q * volumeFraction) / (
        1 - q * volumeFraction
    )
