"""Convert CMYK colors to RGB (RGB channels 0–255; CMYK channels 0–1)."""

import numpy as np


def CMYK2RGB(CMYK=None):
    """Convert one CMYK color or an array of colors with shape ``(..., 4)``.

    CMYK channels are fractions in [0, 1]; returned RGB channels are rounded
    to integers in [0, 255]. If omitted, a random CMYK color is generated.
    """
    if CMYK is None:
        CMYK = np.random.random(4)
    colors = np.asarray(CMYK, dtype=float)
    if colors.shape[-1] != 4:
        raise ValueError("CMYK must have a final dimension of length 4")
    rgb = 255 * (1 - colors[..., :3]) * (1 - colors[..., 3, np.newaxis])
    return np.floor(rgb + 0.5).astype(int)


if __name__ == "__main__":
    print(CMYK2RGB())
