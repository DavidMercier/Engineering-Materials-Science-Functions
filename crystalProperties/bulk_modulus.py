"""Bulk modulus estimated from the source's isotropic elastic constants."""


def bulk_modulus(C12=0.0903, C44=0.0465, *args):
    """Return bulk modulus K in TPa."""
    del args
    E = C44 * (3 * C12 + 2 * C44) / (C12 + C44)
    nu = coeff_poisson(C12, C44)
    return E / (3 * (1 - 2 * nu))


def coeff_poisson(C12, C44):
    return 1 / (2 * (1 + C44 / C12))
