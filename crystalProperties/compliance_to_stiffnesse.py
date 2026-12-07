"""Convert selected crystal compliance constants to stiffness constants."""

import numpy as np


def compliance_to_stiffnesse(structure="hcp", elast_const=None, *args):
    """Return ``[C11,C12,C13,C33,C44,C66]`` in TPa.

    Supported structures are ``bcc``, ``fcc``, and ``hcp``. The original
    MATLAB implementation leaves its ``tri`` and ``tet`` branches empty.
    """
    del args
    if elast_const is None:
        elast_const = [9.62, -4.67, -1.81, 6.84, 21.51, 28.57]
    if isinstance(structure, bytes):
        structure = structure.decode()
    S11, S12, S13, S33, S44, S66 = np.asarray(elast_const, dtype=float)

    if structure in ("bcc", "fcc"):
        C11 = (S11 + S12) / ((S11 - S12) * (S11 + 2 * S12))
        C12 = -S12 / ((S11 - S12) * (S11 + 2 * S12))
        C44 = 1 / S44
        C13, C33, C66 = C12, C11, C44
    elif structure == "hcp":
        s = S33 * (S11 + S12) - 2 * S13**2
        C11 = 0.5 * ((S33 / s) + (1 / (S11 - S12)))
        C12 = 0.5 * ((S33 / s) - (1 / (S11 - S12)))
        C13 = -S13 / s
        C33 = (S11 + S12) / s
        C44 = 1 / S44
        C66 = (S11 - S12) / 2
    else:
        raise NotImplementedError(f"Structure {structure!r} is not implemented")
    return np.array([C11, C12, C13, C33, C44, C66])
