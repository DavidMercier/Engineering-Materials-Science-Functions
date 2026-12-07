"""Convert a hexadecimal sRGB color to integer RGB channels (0–255)."""

import random


def Hex2RGB(Hex=None):
    """Parse ``#RRGGBB`` (or ``RRGGBB``) and return a three-item RGB list."""
    if Hex is None:
        Hex = "#{:06X}".format(random.randrange(1, 256 ** 3))
    value = str(Hex).strip()
    if value.startswith("#"):
        value = value[1:]
    if len(value) != 6:
        raise ValueError("Hex must contain exactly six hexadecimal digits")
    try:
        return [int(value[index : index + 2], 16) for index in (0, 2, 4)]
    except ValueError as exc:
        raise ValueError("Hex must contain exactly six hexadecimal digits") from exc


if __name__ == "__main__":
    print(Hex2RGB())
