"""Voigt (parallel) average of a property."""

import numpy as np


def VoigtAverage(property=None, volumeFraction=None, *args):
    """Return the Voigt average; omitted fractions are randomized as in MATLAB."""
    del args
    if property is None:
        property = [10, 20, 30]
    property = np.asarray(property, dtype=float)
    if volumeFraction is None:
        fractions = np.random.random(property.size)
        volumeFraction = fractions / np.sum(fractions)
    return np.sum(np.asarray(volumeFraction, dtype=float) * property)
