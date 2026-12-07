"""Shared numerical solver for the flat-punch lambda model."""

import numpy as np
from scipy.optimize import brentq


def lambda_fit(Esub, Eind):
    """Return the dimensionless lambda parameter for the modulus ratio."""
    Eratio = Eind / Esub

    def model(lambda_value):
        angle = np.pi * (1 - lambda_value)
        return (
            np.tan(angle) * np.sin(angle)
            + Eratio * (1 - np.cos(angle) - 2 * (1 - lambda_value) ** 2)
        )

    samples = np.linspace(1e-10, 0.5 - 1e-8, 2001)
    values = np.asarray([model(value) for value in samples])
    crossings = np.flatnonzero(values[:-1] * values[1:] < 0)
    if crossings.size == 0:
        raise ValueError("Could not bracket a lambda root in (0, 0.5)")
    # MATLAB's fzero starts at 0.25; choose the bracket nearest that start.
    index = crossings[np.argmin(np.abs(samples[crossings] - 0.25))]
    return brentq(model, samples[index], samples[index + 1], xtol=1e-12)
