"""Convert sRGB colors to HSV (RGB channels 0–255; S/V output 0–100)."""

import numpy as np


def RGB2HSV(RGB=None):
    """Convert RGB ``(..., 3)`` to HSV; hue is degrees and S/V are percentages."""
    if RGB is None:
        RGB = np.random.randint(1, 256, size=3)
    rgb = np.asarray(RGB, dtype=float)
    if rgb.shape[-1] != 3:
        raise ValueError("RGB must have a final dimension of length 3")
    r, g, b = np.moveaxis(rgb / 255, -1, 0)
    maximum = np.max(rgb / 255, axis=-1)
    minimum = np.min(rgb / 255, axis=-1)
    delta = maximum - minimum
    hue = np.zeros_like(maximum)
    nonzero = delta != 0
    red = nonzero & (maximum == r)
    green = nonzero & ~red & (maximum == g)
    blue = nonzero & ~red & ~green
    safe_delta = np.where(nonzero, delta, 1)
    hue = np.where(red, 60 * np.mod((g - b) / safe_delta, 6), hue)
    hue = np.where(green, 60 * ((b - r) / safe_delta + 2), hue)
    hue = np.where(blue, 60 * ((r - g) / safe_delta + 4), hue)
    saturation = np.divide(delta, maximum, out=np.zeros_like(delta), where=maximum != 0)
    return np.stack((hue, saturation * 100, maximum * 100), axis=-1)


if __name__ == "__main__":
    print(RGB2HSV())
