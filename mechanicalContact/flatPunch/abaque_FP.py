"""Plot mean pressure versus applied load and flat-punch contact area."""

import numpy as np
import matplotlib.pyplot as plt


def abaque_FP():
    diameter_flat_punch = np.arange(251, dtype=float)  # microns
    applied_load = np.arange(101, dtype=float) * 0.005  # N
    contact_area = np.pi * ((diameter_flat_punch / 2 * 1e-6) ** 2)  # m²
    X, Y = np.meshgrid(applied_load, contact_area)
    with np.errstate(divide="ignore", invalid="ignore"):
        mean_pressure = 1e-9 * (X / Y)  # GPa, following the MATLAB formula

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")
    ax.plot_surface(X, Y, mean_pressure)
    ax.set_zscale("log")
    ax.set_xlabel("Applied load in N")
    ax.set_ylabel("Contact area in m²")
    ax.set_zlabel("Mean pressure in GPa")
    return fig
