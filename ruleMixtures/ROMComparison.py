"""Calculate and optionally plot rule-of-mixtures comparison curves."""

import numpy as np


def ROMComparison(vF=None, propM=100, propF=400, *, plot=False):
    """Return a dict of Voigt, Reuss, Hill, Halpin–Tsai, and Mooney curves.

    ``vF`` is the reinforcement volume-fraction grid. Plotting is opt-in;
    otherwise this function has no plotting side effects.
    """
    if vF is None:
        vF = np.arange(0, 1.0001, 0.005)
    vF = np.asarray(vF, dtype=float)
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
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            result[f"Mooney_{key}"] = propM * np.exp(
                (2.5 * vF) / (1 - crowding * vF)
            )
    for crowding, aspect, key in (
        (1, 1, "min"),
        (1.5, 7.5, "mean"),
        (2, 15, "max"),
    ):
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            result[f"Mooney2_{key}"] = propM * np.exp(
                (2.5 * vF + 0.407 * (aspect - 1) ** 1.508 * vF)
                / (1 - crowding * vF)
            )

    if plot:
        import matplotlib.pyplot as plt

        curves = (
            (
                ("voigtAverage", "red", "-"),
                ("reussAverage", "blue", "-."),
                ("voigtReussHillAverage", "black", ":"),
                ("HT_min", "green", "-"),
                ("HT_max", "magenta", ":"),
            ),
            (
                ("voigtAverage", "red", "-"),
                ("reussAverage", "blue", "-."),
                ("voigtReussHillAverage", "black", ":"),
                ("Mooney_min", "green", "-"),
                ("Mooney_max", "magenta", ":"),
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
            ("Voigt", "Reuss", "Voigt-Reuss-Hill", "Halpin-Tsai s=1", "Halpin-Tsai s=5"),
            ("Voigt", "Reuss", "Voigt-Reuss-Hill", "Mooney s=1", "Mooney s=2"),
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
