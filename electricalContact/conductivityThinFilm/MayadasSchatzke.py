"""Mayadas-Shatzkes thin-film conductivity approximation."""

import numpy as np


def MayadasSchatzke(s0=None, l0=None, t=None, p=None, R=None, D=50.0, *, plot=False):
    """Return conductivity over thickness, specularity, and reflection arrays.

    ``s0`` is bulk conductivity (Ohm m); ``l0``, ``t``, and ``D`` are in nm.
    The result shape is ``(len(t), len(p), len(R))``. ``R=1`` follows the
    source equation's singular limit and produces infinite conductivity.
    """
    if s0 is None:
        s0 = 1.61e-8
    if l0 is None:
        l0 = 53.0
    if t is None:
        t = np.arange(1.0, 101.0)
    if p is None:
        p = np.arange(0.0, 1.01, 0.1)
    if R is None:
        R = np.arange(0.0, 1.01, 0.2)

    thickness = np.atleast_1d(np.asarray(t, dtype=float))
    specularity = np.atleast_1d(np.asarray(p, dtype=float))
    reflection = np.atleast_1d(np.asarray(R, dtype=float))
    if np.any(thickness <= 0) or l0 <= 0 or D <= 0:
        raise ValueError("Film thickness, mean free path, and grain size must be positive")
    surface = (
        (3 / 8)
        * s0
        * (1 - specularity)[None, :, None]
        * (l0 / thickness)[:, None, None]
    )
    with np.errstate(divide="ignore", invalid="ignore"):
        grain_boundaries = (
            1.5
            * s0
            * (reflection / (1 - reflection))[None, None, :]
            * (l0 / D)
        )
    conductivity = s0 + surface + grain_boundaries

    if plot:
        import matplotlib.pyplot as plt

        widths = np.logspace(0.1, 0.7, specularity.size)
        for p_index, p_value in enumerate(specularity):
            _, ax = plt.subplots()
            for R_index, R_value in enumerate(reflection):
                ax.plot(
                    thickness,
                    conductivity[:, p_index, R_index],
                    linewidth=1 + widths[p_index],
                    label=f"R = {R_value:g}",
                )
            ax.set(
                xlabel="Film thickness (nm)",
                ylabel="Film conductivity (Ohm m)",
                title=f"p = {p_value:g}",
                xlim=(0, np.max(thickness)),
                ylim=(0, 50e-8),
            )
            ax.grid(True)
            ax.legend()
    return conductivity
