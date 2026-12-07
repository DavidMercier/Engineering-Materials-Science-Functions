"""Pressure distribution beneath a circular flat punch (Jordan model)."""

import numpy as np
import matplotlib.pyplot as plt

try:
    from ._lambda_fit import lambda_fit
except ImportError:
    from _lambda_fit import lambda_fit


def pressureFlatPunch_Jordan(Esub=53, Eind=261, load=53, ae=6, *args):
    """Return and plot pressure values; inputs retain the MATLAB units."""
    radial_pos = np.linspace(0, ae, 101)
    fitted_lambda = lambda_fit(Esub, Eind)
    with np.errstate(divide="ignore", invalid="ignore"):
        p_values = (load * (1 - fitted_lambda)) / (
            (np.pi * ae**2) * (ae**2 - radial_pos**2) ** fitted_lambda
        )

    xdata = radial_pos / ae
    fig, ax = plt.subplots()
    ax.plot(xdata, p_values)
    ax.set_xlabel("Radial position / Elastic contact radius")
    ax.set_ylabel("Pressure (in GPa)")
    finite_values = p_values[np.isfinite(p_values)]
    ax.set_ylim(0, np.max(finite_values))
    ax.set_title("Jordan's model")
    return p_values
