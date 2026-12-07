"""Calculate fracture energy using the den Toonder spallation model."""

import numpy as np
import matplotlib.pyplot as plt


def _gamma(E, nu, t, sigmaRes, a, L, beta):
    X = ((a / L) + ((beta * np.pi / 180) / 2)) / (
        (a / L) + (beta * np.pi / 180)
    )
    return (
        1.42 * (E * (np.asarray(t) ** 5) / (L**4)) * (X**2)
        + ((np.asarray(t) * (1 - nu) * (np.asarray(sigmaRes) ** 2)) / E)
        + (
            (3.36 * (1 - nu) * (np.asarray(t) ** 3) * np.asarray(sigmaRes) / (L**2))
            * X
        )
    ) * 1000


def fractureEnergy_Toonder(
    E=None, nu=None, t=None, sigmaRes=None, a=None, L=None, beta=None, *args
):
    """Return Gamma in J/m²; moduli/stress in GPa, lengths in µm, beta in degrees."""
    if all(value is None for value in (E, nu, t, sigmaRes, a, L, beta)):
        nu, a, L, beta = 0.3, 4, 13, 60

        t_values = np.arange(0, 1.0001, 0.1)
        gamma_values = _gamma(20, nu, t_values, 0.05, a, L, beta)
        fig1, ax1 = plt.subplots()
        ax1.plot(t_values, gamma_values, "b-", linewidth=2, markersize=10)
        ax1.set_title(
            "Young's modulus = 20 GPa / ν = 0.3 / a = 4 µm / L = 13 µm / "
            "β = 60° / σr = 50 MPa"
        )
        ax1.set_xlabel("Coating thickness (in micron)")
        ax1.set_ylabel("Fracture energy - Γ (in J)")
        ax1.grid(True)
        ax1.set_ylim(0, 1)

        E_values = np.arange(1, 301)
        gamma_values = _gamma(E_values, nu, 1, 0.05, a, L, beta)
        fig2, ax2 = plt.subplots()
        ax2.plot(E_values, gamma_values, "b-", linewidth=2, markersize=10)
        ax2.set_title(
            "Coating thickness = 1 µm / ν = 0.3 / a = 4 µm / L = 13 µm / "
            "β = 60° / σr = 50 MPa"
        )
        ax2.set_xlabel("Young's modulus (in GPa)")
        ax2.set_ylabel("Fracture energy - Γ (in J)")
        ax2.grid(True)
        ax2.set_ylim(0, 5)

        sigma_values = np.arange(0, 1.0001, 0.05)
        gamma_values = _gamma(20, nu, 1, sigma_values, a, L, beta)
        fig3, ax3 = plt.subplots()
        ax3.plot(sigma_values, gamma_values, "b-", linewidth=2, markersize=10)
        ax3.set_title(
            "Young's modulus = 20 GPa / coating thickness = 1 µm / ν = 0.3 / "
            "a = 4 µm / L = 13 µm / β = 60°"
        )
        ax3.set_xlabel("Residual stress (in GPa)")
        ax3.set_ylabel("Fracture energy - Γ (in J)")
        ax3.grid(True)

        E_values = np.arange(1, 301)
        t_values = np.arange(0, 1.0001, 0.1)
        gamma_values = _gamma(
            E_values[:, None], nu, t_values[None, :], 0.05, a, L, beta
        )
        E_mesh, t_mesh = np.meshgrid(E_values, t_values, indexing="ij")
        fig4 = plt.figure()
        ax4 = fig4.add_subplot(111, projection="3d")
        ax4.plot_surface(E_mesh, t_mesh, gamma_values)
        ax4.set_title("ν = 0.3 / a = 4 µm / L = 13 µm / β = 60° / σr = 50 MPa")
        ax4.set_xlabel("Young's modulus (in GPa)")
        ax4.set_ylabel("Coating thickness (in micron)")
        ax4.set_zlabel("Fracture energy - Γ (in J)")
        ax4.view_init(elev=20, azim=-20)
        return gamma_values

    if any(value is None for value in (E, nu, t, sigmaRes, a, L, beta)):
        raise TypeError("E, nu, t, sigmaRes, a, L, and beta must be supplied together")
    return _gamma(E, nu, t, sigmaRes, a, L, beta)
