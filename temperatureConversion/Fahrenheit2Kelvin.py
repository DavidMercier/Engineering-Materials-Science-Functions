"""Convert temperatures from degrees Fahrenheit to kelvin."""

import numpy as np


def Fahrenheit2Kelvin(TF=68):
    """Convert Fahrenheit to kelvin; accepts scalars or NumPy-compatible arrays."""
    result = 273.15 + (np.asarray(TF) - 32) / 1.8
    return result.item() if result.ndim == 0 else result


if __name__ == "__main__":
    print(Fahrenheit2Kelvin())
