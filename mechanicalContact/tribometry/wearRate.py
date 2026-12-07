"""Calculate exact and approximate wear rates for pin-on-disk testing."""

import numpy as np


def wearRate(r=None, w=None, h=None, R=None, F=None, L=None, *args):
    """Return exact and approximate wear rates in mm³/(N·m)."""
    if all(value is None for value in (r, w, h, R, F, L)):
        R = 10e-3
        w = np.array([1.2, 1.2, 1.1, 1.1]) * 1e-4
        h = np.array([2.6, 2.2, 2.3, 2.2]) * 1e-7
        r = 3e-3
        F = 5
        L = 10000 * 2 * np.pi * R
    elif any(value is None for value in (r, w, h, R, F, L)):
        raise TypeError("r, w, h, R, F, and L must be supplied together")

    widths = np.asarray(w).reshape(-1)
    heights = np.asarray(h).reshape(-1)
    if widths.size != 4 or heights.size != 4:
        raise ValueError("4 widths or lengths of groove are needed !")

    mean_width = np.mean(widths)
    width_ratio = mean_width / r
    if width_ratio < 0.3:
        print("Correct to 1% !")
    elif 0.3 < width_ratio < 0.8:
        print("Correct to 5% !")

    with np.errstate(invalid="ignore"):
        sections = (r**2) * np.arcsin(widths / (2 * r)) - (
            widths / 4 * np.sqrt(4 * r**2 - widths**2)
        )
    total_section = np.mean(sections)
    volume = 2 * np.pi * R * total_section
    volume_approx = (np.pi * R * mean_width**3) / (6 * r)
    wear_rate = (volume * 1e9) / (F * L)
    wear_rate_approx = (volume_approx * 1e9) / (F * L)
    return wear_rate, wear_rate_approx
