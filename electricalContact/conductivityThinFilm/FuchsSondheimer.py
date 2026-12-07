"""Fuchs-Sondheimer thin-film conductivity approximation."""

import numpy as np


def FuchsSondheimer(s0=None, l0=None, t=None, p=None, *, plot=False):
    """Return conductivity for film thicknesses ``t`` and specularities ``p``.

    ``s0`` is bulk conductivity (Ohm m), while ``l0`` and ``t`` are in nm.
    The output has shape ``(len(t), len(p))``. The piecewise approximations
    follow the original MATLAB equations; plotting is opt-in.
    """
    if s0 is None:
        s0 = 1.61e-8
    if l0 is None:
        l0 = 53.0
    if t is None:
        t = np.arange(1.0, 101.0)
    if p is None:
        p = np.arange(0.0, 1.01, 0.1)

    thickness = np.atleast_1d(np.asarray(t, dtype=float))
    specularity = np.atleast_1d(np.asarray(p, dtype=float))
    if np.any(thickness <= 0) or l0 <= 0:
        raise ValueError("Film thickness and mean free path must be positive")

    kappa = thickness / l0
    conductivity = np.empty((thickness.size, specularity.size), dtype=float)
    for index, ratio in enumerate(kappa):
        if ratio < 1:
            conductivity[index] = (
                1 + (3 * l0 / (8 * thickness[index])) * (1 - specularity)
            ) * s0
        else:
            with np.errstate(divide="ignore", invalid="ignore"):
                conductivity[index] = (
                    -(4 / 3)
                    * ((1 - specularity) / (1 + specularity))
                    * (l0 / (thickness[index] * np.log(ratio)))
                    * s0
                )

    if plot:
        import matplotlib.pyplot as plt

        widths = np.logspace(0.1, 0.7, specularity.size)
        _, ax = plt.subplots()
        for index, value in enumerate(specularity):
            ax.semilogy(thickness, conductivity[:, index], linewidth=1 + widths[index])
        ax.set(xlabel="Film thickness (nm)", ylabel="Film conductivity (Ohm m)")
        ax.set_xlim(0, np.max(thickness))
        ax.grid(True)
        ax.legend([f"p = {value:g}" for value in specularity])
    return conductivity
