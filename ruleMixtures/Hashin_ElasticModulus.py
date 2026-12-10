"""Hashin longitudinal elastic-modulus estimate for a fiber composite."""

import numpy as np


def Hashin_ElasticModulus(
    E_M=100,
    E_F=400,
    Poisson_M=0.3,
    Poisson_F=0.3,
    volumeFraction=0.3,
    *args,
):
    """Return the composite longitudinal Young's modulus (GPa)."""
    del args
    if not np.isscalar(E_M) or not np.isfinite(E_M) or E_M <= 0:
        raise ValueError("E_M must be a positive finite scalar.")
    if not np.isscalar(E_F) or not np.isfinite(E_F) or E_F <= 0:
        raise ValueError("E_F must be a positive finite scalar.")
    if not np.isscalar(Poisson_M) or not np.isfinite(Poisson_M) or Poisson_M <= -1 or Poisson_M >= 0.5:
        raise ValueError("Poisson_M must be in (-1, 0.5).")
    if not np.isscalar(Poisson_F) or not np.isfinite(Poisson_F) or Poisson_F <= -1 or Poisson_F >= 0.5:
        raise ValueError("Poisson_F must be in (-1, 0.5).")
    volumeFraction = np.asarray(volumeFraction, dtype=float)
    if np.any(~np.isfinite(volumeFraction)) or np.any(volumeFraction < 0) or np.any(volumeFraction > 1):
        raise ValueError("volumeFraction must contain finite values in [0, 1].")
    L_m = 1 - Poisson_M - 2 * Poisson_M**2
    L_f = 1 - Poisson_F - 2 * Poisson_F**2
    return (
        E_F * volumeFraction
        + E_M * (1 - volumeFraction)
        + 2
        * (Poisson_F - Poisson_M) ** 2
        * volumeFraction
        * (1 - volumeFraction)
        * (1 - Poisson_F)
        / (
            E_M * (1 - Poisson_M) * L_f
            + E_F * (L_m * (1 - volumeFraction) + (1 - Poisson_M) * volumeFraction)
        )
    )
