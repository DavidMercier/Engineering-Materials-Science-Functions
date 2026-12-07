"""Convert temperatures from kelvin to degrees Fahrenheit."""

import numpy as np


def Kelvin2Fahrenheit(TK=293.15):
    """Convert kelvin to Fahrenheit; accepts scalars or NumPy-compatible arrays."""
    result = 32 + 1.8 * (np.asarray(TK) - 273.15)
    return result.item() if result.ndim == 0 else result


if __name__ == "__main__":
    print(Kelvin2Fahrenheit())
