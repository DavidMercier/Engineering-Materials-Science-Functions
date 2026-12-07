"""Convert HSL colors to sRGB (RGB channels 0–255)."""

import numpy as np


def HSL2RGB(HSL=None):
    """Convert HSL ``(..., 3)`` to rounded RGB; hue is degrees, S/L are 0–1.

    Hue is expected in [0, 360); saturation and lightness are fractions in
    [0, 1]. This follows the input scaling used by the original MATLAB code.
    """
    if HSL is None:
        HSL = [np.random.randint(0, 360), *np.random.random(2)]
    hsl = np.asarray(HSL, dtype=float)
    if hsl.shape[-1] != 3:
        raise ValueError("HSL must have a final dimension of length 3")
    h, s, light = np.moveaxis(hsl, -1, 0)
    if np.any((h < 0) | (h >= 360)):
        raise ValueError("Hue must be in [0, 360)")
    chroma = (1 - np.abs(2 * light - 1)) * s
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
    rgb = (rgb + (light - chroma / 2)[..., np.newaxis]) * 255
    return np.floor(rgb + 0.5).astype(int)


if __name__ == "__main__":
    print(HSL2RGB())
