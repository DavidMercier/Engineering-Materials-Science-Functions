"""Hertz stress distributions at a circular contact surface and axis."""

import warnings

import numpy as np
import matplotlib.pyplot as plt


def Hertz_equations(nu=0.3, *args):
    """Return normalized Hertz stresses and create the corresponding plots."""
    if nu <= 0 or nu > 0.5:
        warnings.warn("Wrong input for the Poisson's coefficient...", RuntimeWarning)
        return None

    r_over_a = np.linspace(1e-5, 2, 100)
    z_over_a = np.linspace(1e-4, 3, 100)

    # MATLAB evaluates these fractional powers as complex values outside r/a=1.
    radial_term = np.lib.scimath.power(1 - r_over_a**2, 1.5)
    root_term = np.lib.scimath.sqrt(1 - r_over_a**2)
    stress_radial = -1.5 * (
        (((1 - 2 * nu) / 3) * (1 / r_over_a) ** 2) * (1 - radial_term)
        - root_term
    )
    stress_orthoradial = -1.5 * (
        -(((1 - 2 * nu) / 3) * (1 / r_over_a) ** 2) * (1 - radial_term)
        - (2 * nu) * root_term
    )
    stress_z_surface = -1.5 * (-root_term)

    stress_radial_axis = -(1 + nu) * (
        1 - z_over_a * np.arctan(1 / z_over_a)
    ) + 0.5 * (1 + z_over_a**2) ** -1
    stress_orthoradial_axis = stress_radial_axis.copy()
    stress_z_axis = -1.5 * (1 + z_over_a**2) ** -1
    stress_shear_axis = 0.5 * (stress_z_axis - stress_radial_axis)

    result = {
        "r_over_a": {
            "r_over_a": r_over_a,
            "stress_radial": stress_radial,
            "stress_orthoradial": stress_orthoradial,
            "stress_z": stress_z_surface,
        },
        "z_over_a": {
            "z_over_a": z_over_a,
            "stress_radial": stress_radial_axis,
            "stress_orthoradial": stress_orthoradial_axis,
            "stress_z": stress_z_axis,
            "stress_shear": stress_shear_axis,
        },
    }

    fig, (surface_ax, axis_ax) = plt.subplots(2, 1)
    surface_ax.plot(r_over_a, np.real(stress_radial), "b", linewidth=3)
    surface_ax.plot(r_over_a, np.real(stress_orthoradial), "r", linewidth=3)
    surface_ax.plot(r_over_a, np.real(stress_z_surface), "g", linewidth=3)
    surface_ax.legend(["Radial stress", "Orthoradial stress", "Z stress"])
    surface_ax.set_xlabel("r/a_e")
    surface_ax.set_ylabel("Stress")

    axis_ax.plot(stress_radial_axis, z_over_a, "b", linewidth=3)
    axis_ax.plot(stress_z_axis, z_over_a, "g", linewidth=3)
    axis_ax.plot(stress_shear_axis, z_over_a, "y", linewidth=3)
    axis_ax.legend(["Radial stress", "Z stress", "Shear stress"])
    axis_ax.set_xlabel("Stress")
    axis_ax.set_ylabel("z/a_e")
    axis_ax.set_xlim(axis_ax.get_xlim()[0], 0)
    axis_ax.invert_xaxis()
    axis_ax.invert_yaxis()
    return result
