"""Vegard's law estimate of a binary alloy lattice parameter."""


def VegardLaw(xFraction_A=0.38, paramA=2.935, paramB=3.356, *args):
    """Return the alloy lattice parameter (input parameters in pm)."""
    del args
    return xFraction_A * paramA + (1 - xFraction_A) * paramB
