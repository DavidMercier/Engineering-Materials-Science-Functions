"""Poisson's coefficient derived from elastic constants C12 and C44."""


def coeff_poisson(C12=0.0903, C44=0.0465, *args):
    """Return Poisson's coefficient (elastic constants in TPa)."""
    del args
    return 1 / (2 * (1 + C44 / C12))
