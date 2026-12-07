"""Decohesion parameter for a thin film/substrate interface."""

import numpy as np


def _alpha(Ef, Es, nuf, nus):
    Ef_red = Ef / (1 - nuf**2)
    Es_red = Es / (1 - nus**2)
    return (Ef_red - Es_red) / (Ef_red + Es_red)


def _beta(nuf, nus):
    return (nuf * (1 - 2 * nus) - nus * (1 - 2 * nuf)) / (
        2 * nuf * (1 - nus) + 2 * nus * (1 - nuf)
    )


def Zcoeff_interface(Ef=245, Es=180, nuf=0.3, nus=0.3, l=1, *args):
    """Return dimensionless interface parameter Z."""
    del args
    alpha = _alpha(Ef, Es, nuf, nus)
    beta = _beta(nuf, nus)
    if alpha == 0 and beta == 0:
        g = 1.1215**2
    else:
        ratio = Ef / Es
        D = (l**2 + 2 * l * ratio + ratio) / (2 * (l + ratio))
        I = (
            ratio * (3 * (D - l) ** 2 - 3 * (D - l) + 1)
            + 3 * D * l * (D - l)
            + l**3
        ) / 3
        g = (1 / (l + ratio)) * (
            1 + (l**2 * (l + 1) ** 2) / (4 * (l + ratio) * I)
        )
    return 0.5 * np.pi * g
