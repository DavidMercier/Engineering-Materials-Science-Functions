"""Halpin–Tsai average for a matrix and reinforcement."""


def HalpinTsaiAverage(propM=100, propF=400, volumeFraction=0.3, shapeRatio=1, *args):
    """Return the Halpin–Tsai property average in the input property units."""
    del args
    q = ((propF / propM) - 1) / ((propF / propM) + 2 * shapeRatio)
    return propM * (1 + 2 * shapeRatio * q * volumeFraction) / (
        1 - q * volumeFraction
    )
