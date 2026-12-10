"""Calculate and optionally plot rule-of-mixtures comparison curves."""

import numpy as np

try:
    from .GuthGoldAverage import GuthGoldAverage
    from .HashinShtrikmanBounds import HashinShtrikmanBounds
    from .HirschAverage import HirschAverage
except ImportError:  # pragma: no cover
    from GuthGoldAverage import GuthGoldAverage
    from HashinShtrikmanBounds import HashinShtrikmanBounds
    from HirschAverage import HirschAverage


def ROMComparison(vF=None, propM=100, propF=400, nuM=0.30, nuF=0.20, *, plot=False):
    """Return a dict of Voigt, Reuss, Hill, Halpin–Tsai, Mooney, and extra ROM curves.

    ``vF`` is the reinforcement volume-fraction grid. Plotting is opt-in;
    otherwise this function has no plotting side effects.
    """
    if not np.isscalar(propM) or not np.isfinite(propM) or propM <= 0:
        raise ValueError("propM must be a positive finite scalar.")
    if not np.isscalar(propF) or not np.isfinite(propF) or propF <= 0:
        raise ValueError("propF must be a positive finite scalar.")
    if not np.isscalar(nuM) or not np.isfinite(nuM) or nuM <= -1 or nuM >= 0.5:
        raise ValueError("nuM must be in (-1, 0.5).")
    if not np.isscalar(nuF) or not np.isfinite(nuF) or nuF <= -1 or nuF >= 0.5:
        raise ValueError("nuF must be in (-1, 0.5).")
    if vF is None:
        vF = np.arange(0, 1.0001, 0.005)
    vF = np.asarray(vF, dtype=float)
    if np.any(~np.isfinite(vF)) or np.any(vF < 0) or np.any(vF > 1):
        raise ValueError("vF must contain finite values in [0, 1].")
    vf_col = vF.reshape(-1, 1)
    voigt = vf_col * propF + (1 - vf_col) * propM
    reuss = 1 / ((vf_col / propF) + ((1 - vf_col) / propM))
    hill = (voigt + reuss) / 2

    result = {
        "vF": vF,
        "voigtAverage": voigt,
        "reussAverage": reuss,
        "voigtReussHillAverage": hill,
    }
    for shape in (1, 5):
        q = ((propF / propM) - 1) / ((propF / propM) + 2 * shape)
        result[f"HT_{'min' if shape == 1 else 'max'}"] = (
            propM * (1 + 2 * shape * q * vF) / (1 - q * vF)
        )
    for crowding, key in ((1, "min"), (2, "max")):
        values = np.full(vF.shape, np.nan, dtype=float)
        den = 1 - crowding * vF
        mask = den > 0
        with np.errstate(over="ignore"):
            values[mask] = propM * np.exp((2.5 * vF[mask]) / den[mask])
        result[f"Mooney_{key}"] = values
    for crowding, aspect, key in (
        (1, 1, "min"),
        (1.5, 7.5, "mean"),
        (2, 15, "max"),
    ):
        values = np.full(vF.shape, np.nan, dtype=float)
        den = 1 - crowding * vF
        mask = den > 0
        with np.errstate(over="ignore"):
            values[mask] = propM * np.exp(
                (2.5 * vF[mask] + 0.407 * (aspect - 1) ** 1.508 * vF[mask])
                / den[mask]
            )
        result[f"Mooney2_{key}"] = values

    result["hirsch"] = HirschAverage(propM, propF, vF, 0.4)
    result["guthGold"] = GuthGoldAverage(propM, vF)
    hs_lower, hs_upper, _, _ = HashinShtrikmanBounds(propM, propF, nuM, nuF, vF)
    result["hsLower"] = hs_lower
    result["hsUpper"] = hs_upper

    if plot:
        import matplotlib.pyplot as plt

        curves = (
            (
                ("voigtAverage", "red", "-"),
                ("reussAverage", "blue", "-."),
                ("voigtReussHillAverage", "black", ":"),
                ("HT_min", "green", "-"),
                ("HT_max", "magenta", ":"),
                ("hsLower", "purple", "--"),
                ("hsUpper", "purple", "-"),
            ),
            (
                ("voigtAverage", "red", "-"),
                ("reussAverage", "blue", "-."),
                ("voigtReussHillAverage", "black", ":"),
                ("Mooney_min", "green", "-"),
                ("Mooney_max", "magenta", ":"),
                ("hirsch", "tab:orange", "-"),
                ("guthGold", "tab:blue", "--"),
            ),
            (
                ("voigtAverage", "red", "-"),
                ("reussAverage", "blue", "-."),
                ("voigtReussHillAverage", "black", ":"),
                ("Mooney2_min", "green", "-"),
                ("Mooney2_max", "magenta", ":"),
                ("Mooney2_mean", "yellow", "-"),
            ),
        )
        labels = (
            (
                "Voigt",
                "Reuss",
                "Voigt-Reuss-Hill",
                "Halpin-Tsai s=1",
                "Halpin-Tsai s=5",
                "Hashin-Shtrikman lower",
                "Hashin-Shtrikman upper",
            ),
            ("Voigt", "Reuss", "Voigt-Reuss-Hill", "Mooney s=1", "Mooney s=2", "Hirsch x=0.4", "Guth-Gold"),
            (
                "Voigt",
                "Reuss",
                "Voigt-Reuss-Hill",
                "Mooney s=1 p=1",
                "Mooney s=2 p=15",
                "Mooney s=1.5 p=7.5",
            ),
        )
        figures = []
        for series, legend in zip(curves, labels):
            fig, ax = plt.subplots()
            for name, color, style in series:
                values = np.asarray(result[name]).reshape(-1)
                ax.plot(vF, values, color=color, linestyle=style, linewidth=3)
            ax.legend(legend, loc="best")
            ax.set_xlabel("Reinforcement volume fraction")
            ax.set_ylabel("Composite property")
            ax.set_ylim(propM, propF)
            ax.grid(True)
            figures.append(fig)
        result["figures"] = figures
    return result
