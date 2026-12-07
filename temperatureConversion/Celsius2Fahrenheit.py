"""Convert temperatures from degrees Celsius to degrees Fahrenheit."""

import numpy as np


def Celsius2Fahrenheit(TC=20):
    """Convert Celsius to Fahrenheit; accepts scalars or NumPy-compatible arrays."""
    result = 32 + 1.8 * np.asarray(TC)
    return result.item() if result.ndim == 0 else result


if __name__ == "__main__":
    print(Celsius2Fahrenheit())
