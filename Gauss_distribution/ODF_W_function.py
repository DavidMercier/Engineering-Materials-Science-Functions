"""Gaussian orientation distribution function used for texture descriptions."""

import numpy as np


def ODF_W_function(phi2=None, alpha=None, plot=False):
    """Evaluate the Gaussian ODF for Euler angles and width parameters.

    ``phi2`` is in radians; ``alpha`` is a Gaussian standard-deviation
    parameter in radians. Defaults reproduce the MATLAB defaults (angles
    sampled from 0 to 360 degrees in one-degree increments). The result has
    shape ``(len(phi2), len(alpha))``. Set ``plot=True`` to display curves.
    """
    if phi2 is None:
        phi2 = np.deg2rad(np.arange(361, dtype=float))
    if alpha is None:
        alpha = [0.15235, 0.5, 1, 2]
    angles = np.atleast_1d(np.asarray(phi2, dtype=float))
    widths = np.atleast_1d(np.asarray(alpha, dtype=float))
    if np.any(widths == 0):
        raise ValueError("alpha values must be nonzero")
    values = np.exp(-(angles[:, None] ** 2) / (2 * widths[None, :] ** 2))
    values /= widths[None, :] * np.sqrt(2 * np.pi)

    if plot:
        import matplotlib.pyplot as plt

        for index, width in enumerate(widths):
            shade = index / max(len(widths), 1)
            plt.plot(angles, values[:, index], color=(shade, shade, shade),
                     linewidth=index + 1, label=r"$\alpha={}$".format(width))
        plt.xlim(0, 1)
        plt.ylim(0, 1.5)
        plt.xlabel(r"Euler angle - $\phi_2$")
        plt.ylabel("Orientation distribution function")
        plt.legend()
        plt.show()
    return values


if __name__ == "__main__":
    ODF_W_function(plot=True)
