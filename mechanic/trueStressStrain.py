"""Convert engineering stress/strain values to true stress/strain."""

import numpy as np


def _lowess(x, y, span=2):
    """Small-window local linear smoother, used only for optional plotting."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    count = max(2, min(len(x), int(span)))
    smoothed = np.empty_like(y)
    for i, center in enumerate(x):
        nearest = np.argsort(np.abs(x - center))[:count]
        dx = x[nearest] - center
        scale = np.max(np.abs(dx))
        weights = np.ones_like(dx) if scale == 0 else (1 - (np.abs(dx) / scale) ** 3) ** 3
        design = np.column_stack((np.ones(count), dx))
        weighted_design = design * np.sqrt(weights[:, None])
        weighted_y = y[nearest] * np.sqrt(weights)
        smoothed[i] = np.linalg.lstsq(weighted_design, weighted_y, rcond=None)[0][0]
    return smoothed


def trueStressStrain(
    engineering_stress=None,
    engineering_strain=None,
    *args,
    plot=False,
):
    """Return ``(true_strain, true_stress)`` using the source's units.

    The stress conversion follows ``true_stress = engineering_stress *
    (1 + engineering_strain)``. Set ``plot=True`` to show both curves.
    """
    del args
    if engineering_stress is None:
        engineering_stress = [0, 35, 50, 60, 65, 63, 60, 55, 50]
    if engineering_strain is None:
        engineering_strain = np.arange(0, 45, 5) / 100
    engineering_stress = np.asarray(engineering_stress, dtype=float)
    engineering_strain = np.asarray(engineering_strain, dtype=float)
    if engineering_stress.shape != engineering_strain.shape:
        raise ValueError("engineering_stress and engineering_strain must have matching shapes")

    true_strain = np.log1p(engineering_strain)
    true_stress = engineering_stress * (1 + engineering_strain)

    if plot:
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots()
        ax.plot(engineering_strain, engineering_stress, "b+")
        ax.plot(engineering_strain, _lowess(engineering_strain, engineering_stress), "r-")
        ax.plot(true_strain, true_stress, "ko")
        ax.plot(true_strain, _lowess(true_strain, true_stress), "g-")
        ax.legend(
            [
                "Engineering Stress-Strain curve",
                "Smoothed engineering data",
                "True Stress-Strain curve",
                "Smoothed true data",
            ],
            loc="lower right",
        )
        ax.set_xlabel("Engineering or true stress (GPa)")
        ax.set_ylabel("Engineering or true strain (%)")
        return true_strain, true_stress, fig, ax
    return true_strain, true_stress
