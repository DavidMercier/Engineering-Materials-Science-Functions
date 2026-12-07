"""Hall–Petch relation fit and optional dual-x-axis plot."""

import numpy as np


def HallPetch(S=None, d=None, *, plot=False):
    """Fit ``S = HP0 + HP1/sqrt(d)`` and return ``[HP0, HP1]``.

    ``S`` and ``d`` retain the source input units (stress in GPa, size in
    microns). Set ``plot=True`` to display the fit using ``plotxx``.
    """
    if S is None:
        S = np.array([2.8, 1.7]) * 1e3
    if d is None:
        d = np.array([8, 20])
    S = np.asarray(S, dtype=float)
    d = np.asarray(d, dtype=float)
    if S.shape != d.shape:
        raise ValueError("S and d must have matching shapes")
    design = np.column_stack((np.ones(d.size), 1 / np.sqrt(d.reshape(-1))))
    HP_parameters = np.linalg.lstsq(design, S.reshape(-1), rcond=None)[0]

    if plot:
        try:
            from .ThirdPartyCode.plotxx.plotxx import plotxx
        except ImportError:
            import importlib.util
            from pathlib import Path

            helper = Path(__file__).parent / "ThirdPartyCode" / "plotxx" / "plotxx.py"
            spec = importlib.util.spec_from_file_location("_hallpetch_plotxx", helper)
            plotxx_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(plotxx_module)
            plotxx = plotxx_module.plotxx
        import matplotlib.pyplot as plt

        x1 = d**-0.5
        xlabels = [r"$\sqrt{d}$ in m$^{-2}$", "Grain size (d) in m"]
        ylabels = ["Hardness in MPa", "Hardness in MPa"]
        minX, maxX = 0.1, 1
        axes, _, _ = plotxx(
            x1,
            S,
            d,
            S,
            xlabels,
            ylabels,
            minX,
            maxX,
        )
        axes[0].set_xlim(minX, maxX)
        axes[0].set_ylim(0, round(1.2 * np.max(S)))
        axes[0].grid(True)
        axes[1].set_ylim(0, round(1.2 * np.max(S)))
        axes[1].grid(True)
        fit = HP_parameters[0] + HP_parameters[1] * x1
        axes[0].plot(x1, fit)
        plt.show(block=False)
    return HP_parameters
