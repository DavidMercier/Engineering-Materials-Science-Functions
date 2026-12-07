"""Calculate fracture energy using the Thouless spallation model."""

import numpy as np
import matplotlib.pyplot as plt


def _gamma(E, t, a, L, beta):
    X = (np.tan(np.deg2rad(beta)) + (2 * a / L)) / (
        np.tan(np.deg2rad(beta)) + (a / L)
    )
    return (0.35 * (E * (np.asarray(t) ** 5) / (L**4)) * (X**2)) * 1000


def fractureEnergy_Thouless(E=None, t=None, a=None, L=None, beta=None, *args):
    """Return Gamma in J/m²; E in GPa, lengths in µm, and beta in degrees."""
    if all(value is None for value in (E, t, a, L, beta)):
        t_values = np.arange(0, 1.0001, 0.01)
        gamma_values = _gamma(20, t_values, 4, 13, 60)
        fig1, ax1 = plt.subplots()
        ax1.plot(t_values, gamma_values, "b-", linewidth=2, markersize=10)
        ax1.set_title("Young's modulus = 20 GPa / a = 4 µm / L = 13 µm / β = 60°")
        ax1.set_xlabel("Coating thickness (in micron)")
        ax1.set_ylabel("Fracture energy - Γ (in J)")
        ax1.grid(True)
        ax1.set_ylim(0, 1)

        E_values = np.arange(1, 301)
        gamma_values = _gamma(E_values, 1, 4, 13, 60)
        fig2, ax2 = plt.subplots()
        ax2.plot(E_values, gamma_values, "b-", linewidth=2, markersize=10)
        ax2.set_title("Coating thickness = 1 µm / a = 4 µm / L = 13 µm / β = 60°")
        ax2.set_xlabel("Young's modulus (in GPa)")
        ax2.set_ylabel("Fracture energy - Γ (in J)")
        ax2.grid(True)
        ax2.set_ylim(0, 5)
        return gamma_values
    if any(value is None for value in (E, t, a, L, beta)):
        raise TypeError("E, t, a, L, and beta must be supplied together")
    return _gamma(E, t, a, L, beta)
