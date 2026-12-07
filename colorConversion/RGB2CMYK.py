"""Convert sRGB colors to CMYK (RGB channels 0–255; CMYK channels 0–1)."""

import numpy as np


def RGB2CMYK(RGB=None):
    """Convert RGB ``(..., 3)`` values to CMYK with channels in [0, 1].

    Black (RGB=[0, 0, 0]) produces NaN C/M/Y, matching the MATLAB formula's
    division by zero for full black.
    """
    if RGB is None:
        RGB = np.random.randint(1, 256, size=3)
    rgb = np.asarray(RGB, dtype=float)
    if rgb.shape[-1] != 3:
        raise ValueError("RGB must have a final dimension of length 3")
    normalized = rgb / 255
    black = 1 - np.max(normalized, axis=-1)
    with np.errstate(divide="ignore", invalid="ignore"):
        cmy = (1 - normalized - black[..., np.newaxis]) / (
            1 - black[..., np.newaxis]
        )
    return np.concatenate((cmy, black[..., np.newaxis]), axis=-1)


if __name__ == "__main__":
    print(RGB2CMYK())
