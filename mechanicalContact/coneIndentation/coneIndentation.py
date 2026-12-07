"""Indentation-index relationships from Johnson's and Yu's models."""

import numpy as np
import matplotlib.pyplot as plt


def coneIndentation(E=None, nu=None, beta=None, Y=None, *args):
    """Plot H/Y against X. E and Y are in GPa; beta is in degrees."""
    if E is None and nu is None and beta is None and Y is None:
        X = np.arange(0.1, 1000.0 + 0.05, 0.1)
        beta = 19.7
    elif any(value is None for value in (E, nu, beta, Y)):
        raise TypeError("E, nu, beta, and Y must be supplied together")
    else:
        if nu <= 0 or nu > 0.5:
            import warnings
            warnings.warn("Wrong input for the Poisson's coefficient...", RuntimeWarning)
        X = (E * np.tan(np.deg2rad(beta))) / ((1 - nu**2) * Y)

    with np.errstate(divide="ignore", invalid="ignore"):
        johnson = (2 / 3) * (1 + np.log((1 / 3) * X))
        yu = (X / 2) * np.tanh(
            ((2 / np.cbrt(3)) * (2.845 - 0.023757 * beta)) / (X / 2)
        )

    fig, ax = plt.subplots()
    ax.semilogx(X, johnson, "b", linewidth=3)
    ax.semilogx(X, yu, "r", linewidth=3)
    ax.legend(
        [f"Johnson's model for β = {beta:g}°", f"Yu's model for β = {beta:g}°"],
        loc="lower right",
    )
    ax.set_xlabel("Indentation index (X)")
    ax.set_ylabel("H/Y")
    ax.grid(True)
    ax.set_ylim(0, 4)
    return fig
