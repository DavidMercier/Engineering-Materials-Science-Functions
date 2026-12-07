"""Convert nanohardness in GPa to Vickers hardness (HV)."""


def GPa2HV(nanoHardnessVal=1, *args):
    return 1e3 * nanoHardnessVal / 9.80665
