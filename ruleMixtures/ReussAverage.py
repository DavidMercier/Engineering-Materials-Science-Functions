"""Reuss (inverse/series) average of a property."""

import numpy as np


def ReussAverage(property=None, volumeFraction=None, *args):
    """Return the Reuss average; omitted fractions are randomized as in MATLAB."""
    del args
    if property is None:
        property = [10, 20, 30]
    property = np.asarray(property, dtype=float)
    if volumeFraction is None:
        fractions = np.random.random(property.size)
        volumeFraction = fractions / np.sum(fractions)
    volumeFraction = np.asarray(volumeFraction, dtype=float)
    return 1 / np.sum(volumeFraction / property)
