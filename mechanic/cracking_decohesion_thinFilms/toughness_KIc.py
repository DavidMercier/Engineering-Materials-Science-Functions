"""Fracture toughness calculated from fracture energy."""


def toughness_KIc(Gamma=11.8, E=245, nu=0.3, *args):
    """Return fracture toughness in MPa·m**0.5 (Gamma in J/m², E in GPa)."""
    del args
    return ((Gamma * 1e-6) * (E * 1e3) / (1 - nu**2)) ** 0.5
