"""Load and stress curves for a conical Belleville disk spring."""

import numpy as np


def BellevilleDiskSpring(
    t=0.3,
    t1=0.3,
    h=0.45,
    a=6.0,
    b=3.2,
    E=206.0,
    nu=0.3,
    *,
    plot=False,
):
    """Return deflection, load, and stresses at points A, B, C, D, and OM.

    Geometry is in mm, modulus and stress in GPa, and load in kN. ``E`` may
    be a scalar or a sequence of moduli; result arrays are (deflection, E).
    """
    moduli = np.atleast_1d(np.asarray(E, dtype=float))
    ab = a / b
    h0 = h - t
    C1 = (t1 / t) ** 2 / (
        (0.25 * (h / t) - (t1 / t) + 0.75)
        * ((5 / 8) * (h / t) - (t1 / t) + 3 / 8)
    )
    C2 = (C1 / (t1 / t) ** 3) * ((5 / 32) * ((h / t) - 1) ** 2 + 1)
    K1 = (1 / np.pi) * ((ab - 1) / ab) ** 2 / (
        ((ab + 1) / (ab - 1)) - (2 / np.log(ab))
    )
    K2 = (6 / np.pi) * (((ab - 1) / np.log(ab)) - 1) / np.log(ab)
    K3 = (3 / np.pi) * ((ab - 1) / np.log(ab))
    K4 = np.sqrt(-C1 / 2 + np.sqrt((C1 / 2) ** 2 + C2))
    step = 0.01 if h0 < 1 else 0.1
    delta = np.arange(0, h0 + step * 0.5, step)
    d = delta[:, None]
    e = moduli[None, :]
    factor = 4 * e / (1 - nu**2)
    with np.errstate(divide="ignore", invalid="ignore"):
        P = factor * (t**4 / (K1 * a**2)) * (d / t) * (
            ((h0 / t - d / t) * (h0 / t - d / (2 * t))) + 1
        )
        stress_factor = factor * (t**2 / (K1 * a**2)) * K4 * (d / t)
        sA = -stress_factor * (K4 * K2 * (h0 / t - d / (2 * t)) + K3)
        sB = -stress_factor * (K4 * K2 * (h0 / t - d / (2 * t)) - K3)
        sC = -stress_factor / ab * (
            K4 * (K2 - 2 * K3) * (h0 / t - d / (2 * t)) - K3
        )
        sD = -stress_factor / ab * (
            K4 * (K2 - 2 * K3) * (h0 / t - d / (2 * t)) + K3
        )
        sOM = factor * (t**2 / (K1 * a**2)) * K4 * (d / t) * (3 / np.pi)

    results = {
        "deflection": delta,
        "P": P,
        "sA": sA,
        "sB": sB,
        "sC": sC,
        "sD": sD,
        "sOM": sOM,
    }
    if plot:
        import matplotlib.pyplot as plt

        labels = ("P", "sA", "sB", "sC", "sD", "sOM")
        ylabels = (
            "Load (kN)",
            "Stress at point A (GPa)",
            "Stress at point B (GPa)",
            "Stress at point C (GPa)",
            "Stress at point D (GPa)",
            "Stress at point OM (GPa)",
        )
        for key, ylabel in zip(labels, ylabels):
            _, ax = plt.subplots()
            for index, modulus in enumerate(moduli):
                x = delta if key == "P" else P[:, index]
                y = P[:, index] if key == "P" else results[key][:, index]
                ax.plot(x, y, label=f"E={modulus:g} GPa")
            ax.set(
                xlabel="Deflection (mm)" if key == "P" else "Load (kN)",
                ylabel=ylabel,
            )
            ax.grid(True)
            ax.legend()
    return results
