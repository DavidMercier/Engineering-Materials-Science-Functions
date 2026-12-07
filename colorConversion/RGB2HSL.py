"""Convert sRGB colors to HSL (RGB channels 0–255; S/L output 0–100)."""

import numpy as np


def RGB2HSL(RGB=None):
    """Convert RGB ``(..., 3)`` to HSL; hue is degrees and S/L are percentages."""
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
    hue = np.where(red, 60 * np.mod((g - b) / np.where(nonzero, delta, 1), 6), hue)
    hue = np.where(green, 60 * ((b - r) / np.where(nonzero, delta, 1) + 2), hue)
    hue = np.where(blue, 60 * ((r - g) / np.where(nonzero, delta, 1) + 4), hue)
    light = (maximum + minimum) / 2
    saturation = np.divide(
        delta,
        1 - np.abs(2 * light - 1),
        out=np.zeros_like(delta),
        where=delta != 0,
    )
    return np.stack((hue, saturation * 100, light * 100), axis=-1)


if __name__ == "__main__":
    print(RGB2HSL())
