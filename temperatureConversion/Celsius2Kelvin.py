"""Convert temperatures from degrees Celsius to kelvin."""

import numpy as np


def Celsius2Kelvin(TC=25):
    """Convert Celsius to kelvin; accepts scalars or NumPy-compatible arrays."""
    result = np.asarray(TC) + 273.15
    return result.item() if result.ndim == 0 else result


if __name__ == "__main__":
    print(Celsius2Kelvin())
