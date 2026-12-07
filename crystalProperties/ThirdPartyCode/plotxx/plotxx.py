"""Matplotlib implementation of the MATLAB plotxx dual-x-axis helper."""


def plotxx(x1, y1, x2, y2, xlabels=None, ylabels=None, minX=None, maxX=None):
    """Plot two series with bottom and top x axes; return axes and line handles.

    The first axis uses ``x1``; the top axis uses ``x2``. ``minX`` and
    ``maxX`` control the source-compatible bottom-axis limits.
    """
    import numpy as np
    import matplotlib.pyplot as plt

    if xlabels is None:
        xlabels = [" ", " "]
    if ylabels is None:
        ylabels = [" ", " "]
    if isinstance(xlabels, str) or isinstance(ylabels, str):
        raise TypeError("xlabels and ylabels must be sequences of strings")
    if len(xlabels) < 2 or len(ylabels) < 1:
        raise ValueError("xlabels must contain two strings and ylabels at least one")
    if len(ylabels) == 1:
        ylabels = [ylabels[0], " "]
    if len(ylabels) < 2:
        raise ValueError("ylabels must contain at least one or two strings")

    x1, y1, x2, y2 = (np.asarray(v) for v in (x1, y1, x2, y2))
    fig, ax1 = plt.subplots()
    line1, = ax1.plot(x1, y1, "r+")
    if minX is not None and maxX is not None:
        ax1.set_xlim(minX, maxX)
    ax2 = ax1.twiny()
    line2, = ax2.plot(x2, y2, color="white", linewidth=1)
    if minX is not None and maxX is not None and minX != 0 and maxX != 0:
        ax2.set_xlim(maxX**-2, minX**-2)
    ax1.set_xlabel(xlabels[0])
    ax2.set_xlabel(xlabels[1])
    ax1.set_ylabel(ylabels[0])
    ax2.set_ylabel(ylabels[1])
    ax2.xaxis.set_label_position("top")
    return (ax1, ax2), line1, line2
