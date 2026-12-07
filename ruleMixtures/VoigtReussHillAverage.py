"""Voigt–Reuss–Hill average of a property."""

import numpy as np


def VoigtReussHillAverage(property=None, volumeFraction=None, *args):
    """Return the arithmetic mean of Voigt and Reuss averages."""
    del args
    if property is None:
        property = [10, 20, 30]
    property = np.asarray(property, dtype=float)
    if volumeFraction is None:
        fractions = np.random.random(property.size)
        volumeFraction = fractions / np.sum(fractions)
    volumeFraction = np.asarray(volumeFraction, dtype=float)
    voigt = np.sum(volumeFraction * property)
    reuss = 1 / np.sum(volumeFraction / property)
    return (voigt + reuss) / 2
