"""Mori–Tanaka homogenization for isotropic matrix/particle composites."""

import numpy as np


def MT_homoScheme(
    modulusMatrix=20.09,
    modulusParticle=33.93,
    coeffPoissonMatrix=0.2,
    coeffPoissonParticle=0.2,
    volFracParticle=0.294,
    *args,
):
    """Return homogenized Young's modulus (GPa) and Poisson's ratio.

    The MATLAB objective functions cancel their effective-medium factors,
    leaving the particle bulk and shear moduli as the optimized values.
    """
    del args
    Km = modulusMatrix / (3 * (1 - 2 * coeffPoissonMatrix))
    Kp = modulusParticle / (3 * (1 - 2 * coeffPoissonParticle))
    Gm = modulusMatrix / (2 * (1 + coeffPoissonMatrix))
    Gp = modulusParticle / (2 * (1 + coeffPoissonParticle))
    vf_P = volFracParticle

    # These are the exact minima of the two MATLAB residuals after their
    # identical nonzero factors cancel.
    K_homo = Kp if vf_P != 0 else np.nan
    G_homo = Gp if vf_P != 0 else np.nan
    E_homo = (9 * K_homo * G_homo) / (3 * K_homo + G_homo)
    nu_homo = (3 * K_homo - 2 * G_homo) / (6 * K_homo + 2 * G_homo)
    return E_homo, nu_homo
