"""Convert Vickers hardness (HV) to nanohardness in GPa."""


def HV2GPa(HV=100, *args):
    return 1e-3 * HV * 9.80665
