"""Voigt–Reuss–Hill average of a property."""

import numpy as np


def VoigtReussHillAverage(property=None, volumeFraction=None, *args):
    """Return the arithmetic mean of Voigt and Reuss averages."""
    del args
    if property is None:
        property = [10, 20, 30]
    property = np.asarray(property, dtype=float).reshape(-1)
    if property.size == 0 or np.any(~np.isfinite(property)):
        raise ValueError("property must be a non-empty finite numeric vector.")
    if np.any(property <= 0):
        raise ValueError("property entries must be > 0 for Reuss averaging.")
    if volumeFraction is None:
        fractions = np.random.random(property.size)
        volumeFraction = fractions / np.sum(fractions)
    volumeFraction = np.asarray(volumeFraction, dtype=float).reshape(-1)
    if volumeFraction.size != property.size:
        raise ValueError("property and volumeFraction must have the same number of elements.")
    if np.any(~np.isfinite(volumeFraction)):
        raise ValueError("volumeFraction must contain finite values.")
    if np.any(volumeFraction < 0):
        raise ValueError("volumeFraction entries must be >= 0.")
    if abs(float(np.sum(volumeFraction)) - 1.0) > 1e-10:
        raise ValueError("volumeFraction must sum to 1.")
    voigt = np.sum(volumeFraction * property)
    reuss = 1 / np.sum(volumeFraction / property)
    return float((voigt + reuss) / 2)
