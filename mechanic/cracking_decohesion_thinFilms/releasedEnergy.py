"""Energy released during thin-film cracking."""


def releasedEnergy(Z=1.46, sigma=0.934, h=0.1, Ef=245, nuf=0.3, *args):
    """Return released energy ``Gc`` in J/m² (sigma in GPa, h in microns)."""
    del args
    return (Z * sigma**2 * h) / (Ef / (1 - nuf**2)) * 1e3
