"""Strain induced in a multilayer structure bent to a given radius."""

import numpy as np


def strainMultiLayer(
    E=None,
    nu=None,
    t=None,
    z_ind=3,
    R=None,
    *,
    plot=False,
):
    """Return layer-stack strain for each radius (strain is dimensionless).

    Inputs use the MATLAB conventions: ``E`` in GPa, ``t`` and ``R`` in mm,
    and ``z_ind`` is a one-based layer index. Plotting is opt-in.
    """
    if E is None:
        E = [[72.9, 289, 70, 100], [9.1, 289, 70, 100]]
    if nu is None:
        nu = [[0.208, 0.3, 0.3, 0.3], [0.3, 0.3, 0.3, 0.3]]
    if t is None:
        t = np.array([[100, 0.55, 2.3, 0.45], [25, 0.55, 2.3, 0.45]]) / 1e3
    if R is None:
        R = np.arange(0, 140.0001, 0.1)

    E = np.asarray(E, dtype=float)
    nu = np.asarray(nu, dtype=float)
    t = np.asarray(t, dtype=float)
    R = np.asarray(R, dtype=float)
    if E.ndim == 1:
        E = E.reshape(1, -1)
    if nu.ndim == 1:
        nu = nu.reshape(1, -1)
    if t.ndim == 1:
        t = t.reshape(1, -1)
    if E.shape != nu.shape or E.shape != t.shape:
        raise ValueError("E, nu, and t must have the same shape")
    if not 1 <= z_ind <= t.shape[1]:
        raise IndexError("z_ind is a one-based layer index")

    E_red = E / (1 - nu**2)
    z_film = np.zeros_like(t)
    z_film[:, 0] = t[:, 0] / 2
    for ii in range(1, t.shape[1]):
        z_film[:, ii] = t[:, ii] / 2 + np.sum(t[:, :ii], axis=1)
    z_na = np.sum(E_red * t * z_film, axis=1) / np.sum(E_red * t, axis=1)
    strainML = (z_film[:, z_ind - 1, None] - z_na[:, None]) / R.reshape(1, -1)

    if plot:
        import matplotlib.pyplot as plt

        colors = ["b", "r", "k", (0.5, 0.6, 0.7), (0.8, 0.2, 0.6), "c", "m", "g", "y"]
        fig, ax = plt.subplots()
        for jj, strain in enumerate(strainML):
            ax.plot(R, strain * 100, linewidth=3, color=colors[jj % len(colors)])
        ax.set_xlabel("Radius of curvature (in mm)")
        ax.set_ylabel("Strain induced (%)")
        ax.set_xlim(0, np.max(R))
        ax.set_ylim(0, 0.35)
        ax.set_title("Strain in a bent multilayer structure")
        ax.grid(True)
        if strainML.shape[0] == 2:
            ax.legend(["100um glass", "25um polyimide"], loc="upper right")
        return strainML, fig, ax
    return strainML
