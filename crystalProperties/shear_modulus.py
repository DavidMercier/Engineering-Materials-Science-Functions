"""Shear modulus estimated from elastic constants C12 and C44."""


def shear_modulus(C12=0.0903, C44=0.0465, *args):
    """Return shear modulus G in TPa."""
    del args
    E = C44 * (3 * C12 + 2 * C44) / (C12 + C44)
    nu = 1 / (2 * (1 + C44 / C12))
    return E / (2 * (1 + nu))
