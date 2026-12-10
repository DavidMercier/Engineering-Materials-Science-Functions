"""Hashin-Shtrikman lower and upper bounds for isotropic two-phase composites."""

import numpy as np


def HashinShtrikmanBounds(E_M=100, E_F=400, Poisson_M=0.3, Poisson_F=0.3, volumeFraction=0.3, *args):
    """Return (hsLower, hsUpper, nuLower, nuUpper)."""
    del args
    if not np.isscalar(E_M) or not np.isfinite(E_M) or E_M <= 0:
        raise ValueError("E_M must be a positive finite scalar.")
    if not np.isscalar(E_F) or not np.isfinite(E_F) or E_F <= 0:
        raise ValueError("E_F must be a positive finite scalar.")
    if not np.isscalar(Poisson_M) or not np.isfinite(Poisson_M) or Poisson_M <= -1 or Poisson_M >= 0.5:
        raise ValueError("Poisson_M must be in (-1, 0.5).")
    if not np.isscalar(Poisson_F) or not np.isfinite(Poisson_F) or Poisson_F <= -1 or Poisson_F >= 0.5:
        raise ValueError("Poisson_F must be in (-1, 0.5).")
    vf = np.asarray(volumeFraction, dtype=float)
    if np.any(~np.isfinite(vf)) or np.any(vf < 0) or np.any(vf > 1):
        raise ValueError("volumeFraction must contain finite values in [0, 1].")
    vm = 1 - vf

    K_M = E_M / (3 * (1 - 2 * Poisson_M))
    K_F = E_F / (3 * (1 - 2 * Poisson_F))
    G_M = E_M / (2 * (1 + Poisson_M))
    G_F = E_F / (2 * (1 + Poisson_F))

    if abs(K_F - K_M) < np.finfo(float).eps and abs(G_F - G_M) < np.finfo(float).eps:
        hs = np.full(vf.shape, E_M, dtype=float)
        nu = np.full(vf.shape, Poisson_M, dtype=float)
        return hs, hs.copy(), nu, nu.copy()

    K12 = K_M + vf / (1 / (K_F - K_M) + 3 * vm / (3 * K_M + 4 * G_M))
    K21 = K_F + vm / (1 / (K_M - K_F) + 3 * vf / (3 * K_F + 4 * G_F))
    G12 = G_M + vf / (1 / (G_F - G_M) + 6 * vm * (K_M + 2 * G_M) / (5 * G_M * (3 * K_M + 4 * G_M)))
    G21 = G_F + vm / (1 / (G_M - G_F) + 6 * vf * (K_F + 2 * G_F) / (5 * G_F * (3 * K_F + 4 * G_F)))

    K_lower = np.minimum(K12, K21)
    K_upper = np.maximum(K12, K21)
    G_lower = np.minimum(G12, G21)
    G_upper = np.maximum(G12, G21)

    hs_lower = 9 * K_lower * G_lower / (3 * K_lower + G_lower)
    hs_upper = 9 * K_upper * G_upper / (3 * K_upper + G_upper)
    nu_lower = (3 * K_lower - 2 * G_lower) / (2 * (3 * K_lower + G_lower))
    nu_upper = (3 * K_upper - 2 * G_upper) / (2 * (3 * K_upper + G_upper))
    return hs_lower, hs_upper, nu_lower, nu_upper
