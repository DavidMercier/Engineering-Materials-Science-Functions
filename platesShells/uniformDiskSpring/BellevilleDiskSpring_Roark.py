"""Roark-formula load and stress curves for a Belleville spring."""

import numpy as np


def BellevilleDiskSpring_Roark(
    t=12.0,
    h=18.0,
    a=225.0,
    b=114.0,
    E=(190.0, 210.0),
    nu=0.3,
    *,
    plot=False,
):
    """Return deflection, load, and point-A/point-B stresses.

    Geometry and deflection are in mm; modulus, load, and stress are in GPa,
    kN, and GPa respectively. Output arrays have shape (deflection, modulus).
    """
    moduli = np.atleast_1d(np.asarray(E, dtype=float))
    ab_ratio = a / b
    log_ratio = np.log(ab_ratio)
    M = (6 / (np.pi * log_ratio)) * ((ab_ratio - 1) / ab_ratio) ** 2
    C1 = (6 / (np.pi * log_ratio)) * (
        (ab_ratio - 1) / log_ratio - 1
    )
    C2 = (6 / (np.pi * log_ratio)) * ((ab_ratio - 1) / 2)
    delta = np.arange(0, 10.0 + 0.05, 0.1)
    d = delta[:, None]
    e = moduli[None, :]
    denominator = (1 - nu**2) * M * a**2
    P = (e * d / denominator) * (
        (h - d) * (h - d / 2) * t + t**3
    )
    sA = (-e * d / denominator) * (C1 * (h - d / 2) + C2 * t)
    sB = (-e * d / denominator) * (C1 * (h - d / 2) - C2 * t)
    result = {"deflection": delta, "P": P, "sA": sA, "sB": sB}
    if plot:
        import matplotlib.pyplot as plt

        for key, ylabel in (("P", "Load (kN)"), ("sA", "Stress at point A (GPa)"), ("sB", "Stress at point B (GPa)")):
            _, ax = plt.subplots()
            for index, modulus in enumerate(moduli):
                x = delta if key == "P" else P[:, index]
                y = P[:, index] if key == "P" else result[key][:, index]
                ax.plot(x, y, label=f"E={modulus:g} GPa")
            ax.set(
                xlabel="Deflection (mm)" if key == "P" else "Load (kN)",
                ylabel=ylabel,
            )
            ax.grid(True)
            ax.legend()
    return result
