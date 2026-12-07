"""Calculate Vickers hardness from load and mean indentation diameter."""

import numpy as np


def VickersHardness(load, diam):
    """Return HV; load is in kgf and diam is in mm."""
    return 2 * np.sin(np.deg2rad(136 / 2)) * load / (diam**2)
