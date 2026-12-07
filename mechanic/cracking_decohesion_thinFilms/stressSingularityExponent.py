"""Stress singularity exponent over the source Dundurs-parameter grid."""

import numpy as np


def _equation(alpha, beta, exponent):
    return (
        np.cos(exponent * np.pi)
        - 2 * ((alpha - beta) / (1 - beta)) * (1 - exponent) ** 2
        + (alpha - beta**2) / (1 - beta**2)
    )


def _root(alpha, beta, guess=0.5):
    """Newton iteration for the scalar equation used by MATLAB fzero."""
    x = float(guess)
    for _ in range(100):
        value = _equation(alpha, beta, x)
        derivative = -np.pi * np.sin(np.pi * x) + 4 * (
            (alpha - beta) / (1 - beta)
        ) * (1 - x)
        if abs(derivative) < 1e-14:
            break
        step = value / derivative
        x -= step
        if abs(step) < 1e-12:
            return x
    if abs(_equation(alpha, beta, x)) < 1e-9:
        return x
    raise RuntimeError(f"Could not find root for alpha={alpha}, beta={beta}")


def stressSingularityExponent(*, plot=False):
    """Return the exponent matrix and alpha/beta grids; optionally plot it.

    The MATLAB function only plots and does not declare outputs. Python callers
    receive ``(s, alpha, beta)`` so the computed grid can also be used directly.
    """
    alpha = np.arange(-1, 1.0001, 0.02)
    beta = np.arange(0, 0.5001, 0.1)
    s = np.empty((alpha.size, beta.size))
    for ii, a in enumerate(alpha):
        for jj, b in enumerate(beta):
            s[ii, jj] = _root(a, b)

    if plot:
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots()
        for jj, b in enumerate(beta):
            ax.plot(alpha, s[:, jj], linewidth=4 / (jj + 1), label=rf"$\beta$ = {b:g}")
        ax.legend(loc="upper left")
        ax.set_xlabel(r"$\alpha$")
        ax.set_ylabel("Stress singularity exponent")
        return s, alpha, beta, fig, ax
    return s, alpha, beta
