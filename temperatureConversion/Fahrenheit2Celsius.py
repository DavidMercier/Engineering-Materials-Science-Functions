"""Convert temperatures from degrees Fahrenheit to degrees Celsius."""

import numpy as np


def Fahrenheit2Celsius(TF=20):
    """Convert Fahrenheit to Celsius; accepts scalars or NumPy-compatible arrays."""
    result = (np.asarray(TF) - 32) / 1.8
    return result.item() if result.ndim == 0 else result


if __name__ == "__main__":
    print(Fahrenheit2Celsius())
