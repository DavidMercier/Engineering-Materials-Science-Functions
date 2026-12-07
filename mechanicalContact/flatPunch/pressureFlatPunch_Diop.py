"""Pressure distribution beneath a circular flat punch (Diop model)."""

import numpy as np
import matplotlib.pyplot as plt

try:
    from ._lambda_fit import lambda_fit
except ImportError:
    from _lambda_fit import lambda_fit


def pressureFlatPunch_Diop(Esub=53, Eind=261, load=10, ae=6, *args):
    """Return and plot pressure values; moduli are GPa, load mN, radius µm."""
    ae = ae * 1e-6  # m
    load = load * 1e-3  # N
    radial_pos = np.linspace(0, ae, 101)
    fitted_lambda = lambda_fit(Esub, Eind)
    with np.errstate(divide="ignore", invalid="ignore"):
        p_values = (load * (1 - fitted_lambda)) / (
            (1 - (radial_pos / ae) ** 2) ** fitted_lambda
        )

    xdata = radial_pos / ae
    fig, ax = plt.subplots()
    ax.plot(xdata, p_values)
    ax.set_xlabel("Radial position / Elastic contact radius")
    ax.set_ylabel("Pressure (in GPa)")
    finite_values = p_values[np.isfinite(p_values)]
    ax.set_ylim(0, np.max(finite_values))
    ax.set_title("Diop's model")
    return p_values
