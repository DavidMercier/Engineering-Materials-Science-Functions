"""Minimal Python counterpart to the MTEX EBSD visualization demo.

MTEX's interactive wizard, grain reconstruction, and detailed boundary
analysis do not have a drop-in Python equivalent. This script uses orix to
load an EBSD file in a supported format and inspect/plot its crystal map.
Install the optional dependency with ``pip install -r requirements-ebsd.txt``.
"""

from pathlib import Path


def load_ebsd_map(filename):
    """Load an EBSD crystal map using orix (for example, .ang or supported HDF5)."""
    try:
        from orix.io import load
    except ImportError as exc:
        raise ImportError(
            "The EBSD demo requires the optional 'orix' package; "
            "install requirements-ebsd.txt."
        ) from exc
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(f"EBSD input file not found: {path}")
    return load(path)


def run(filename):
    """Load, report, and plot an EBSD crystal map; return the map object."""
    crystal_map = load_ebsd_map(filename)
    print(crystal_map)
    crystal_map.plot()
    return crystal_map


if __name__ == "__main__":
    import argparse
    import matplotlib.pyplot as plt

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("filename", help="Path to an EBSD file supported by orix")
    arguments = parser.parse_args()
    run(arguments.filename)
    plt.show()
