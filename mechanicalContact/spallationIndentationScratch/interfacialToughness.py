"""Calculate interfacial fracture toughness."""


def interfacialToughness(Gamma=1, Eint=20, *args):
    """Return toughness in MPa·m**0.5; Gamma is J/m², Eint is GPa."""
    return ((Gamma * 1e-6) * (Eint * 1e3)) ** 0.5
