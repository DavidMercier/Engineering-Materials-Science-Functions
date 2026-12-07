"""Estimate tunnel resistance for a metallic contact separated by an oxide."""

import numpy as np


def tunnelResistance(
    h=6.62607004e-34,
    e=-1.602e-19,
    me=9.109e-31,
    phi=2.0,
    tf=2.0,
    ac=None,
    *,
    plot=False,
):
    """Return tunnel resistance in ohms.

    ``phi`` is the barrier energy in eV, ``tf`` the oxide thickness in nm,
    and ``ac`` contact radius in microns. When omitted, ``ac`` uses the
    source script's broad radius sweep. Plotting is opt-in.
    """
    if ac is None:
        ac = np.arange(0.01, 1e7, 100.0)
    thickness_m = np.asarray(tf, dtype=float) * 1e-9
    radius_m = np.asarray(ac, dtype=float) * 1e-6
    contact_area = np.pi * radius_m**2
    barrier = np.sqrt(2 * me * phi * 1.6e-19)
    with np.errstate(over="ignore", divide="ignore", invalid="ignore"):
        resistance = (
            2
            * (thickness_m / contact_area)
            * (h / e) ** 2
            * (2 / (3 * barrier))
            * np.exp((barrier * 4 * np.pi * thickness_m) / h)
        )
    if plot:
        import matplotlib.pyplot as plt

        _, ax = plt.subplots()
        ax.loglog(contact_area * 1e6, resistance, "k", linewidth=2)
        ax.set(
            xlim=(1e-10, 1e7),
            ylim=(1e-2, 1e14),
            xlabel="Contact area (mm^2)",
            ylabel="Tunnel contact resistance (Ohm)",
        )
        ax.grid(True)
    return resistance
