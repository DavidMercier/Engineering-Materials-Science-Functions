"""Convert HSV colors to sRGB (RGB channels 0–255)."""

import numpy as np


def HSV2RGB(HSV=None):
    """Convert HSV ``(..., 3)`` to rounded RGB; hue is degrees, S/V are 0–1."""
    if HSV is None:
        HSV = [np.random.randint(0, 360), *np.random.random(2)]
    hsv = np.asarray(HSV, dtype=float)
    if hsv.shape[-1] != 3:
        raise ValueError("HSV must have a final dimension of length 3")
    h, s, value = np.moveaxis(hsv, -1, 0)
    if np.any((h < 0) | (h >= 360)):
        raise ValueError("Hue must be in [0, 360)")
    chroma = value * s
    x = chroma * (1 - np.abs(np.mod(h / 60, 2) - 1))
    sector = np.floor(h / 60).astype(int)
    zeros = np.zeros_like(chroma)
    choices = (
        (chroma, x, zeros),
        (x, chroma, zeros),
        (zeros, chroma, x),
        (zeros, x, chroma),
        (x, zeros, chroma),
        (chroma, zeros, x),
    )
    rgb = np.stack(
        [np.choose(sector, [choice[channel] for choice in choices]) for channel in range(3)],
        axis=-1,
    )
    rgb = (rgb + (value - chroma)[..., np.newaxis]) * 255
    return np.floor(rgb + 0.5).astype(int)


if __name__ == "__main__":
    print(HSV2RGB())
