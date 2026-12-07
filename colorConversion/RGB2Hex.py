"""Convert integer sRGB channels (0–255) to a ``#RRGGBB`` string."""

import numpy as np


def RGB2Hex(RGB=None):
    """Convert one RGB triple to uppercase six-digit hexadecimal notation."""
    if RGB is None:
        RGB = np.random.randint(1, 256, size=3)
    rgb = np.asarray(RGB)
    if rgb.shape != (3,):
        raise ValueError("RGB must be a single three-channel color")
    if np.any(rgb < 0) or np.any(rgb > 255) or np.any(rgb != np.floor(rgb)):
        raise ValueError("RGB channels must be integers in [0, 255]")
    return "#{:02X}{:02X}{:02X}".format(*(int(channel) for channel in rgb))


if __name__ == "__main__":
    print(RGB2Hex())
