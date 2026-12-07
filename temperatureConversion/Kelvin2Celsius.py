"""Convert temperatures from kelvin to degrees Celsius."""

import numpy as np


def Kelvin2Celsius(TK=293.15):
    """Convert kelvin to Celsius; accepts scalars or NumPy-compatible arrays."""
    result = np.asarray(TK) - 273.15
    return result.item() if result.ndim == 0 else result


if __name__ == "__main__":
    print(Kelvin2Celsius())
