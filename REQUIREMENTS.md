# Requirements

## MATLAB

The functions and scripts were developed with MATLAB R2014a and R2015a. These
are the only releases stated by the project; compatibility with other releases
has not been systematically verified. The general-purpose functions use
standard MATLAB functionality. Individual scripts may require graphics,
interactive input, or file-reading features.

## Optional dependencies

- **Optimization Toolbox** - `crystalProperties/HallPetch.m` uses it when
  available for curve fitting. The function has a built-in `fminsearch`
  fallback when the toolbox is unavailable.
- **MTEX** - required only for the EBSD workflow in `mtex_scripts/demo.m`.
  Install and configure MTEX separately before running that demo. EBSD input
  data is also required and is not included here.

No Python packages, `requirements.txt`, or package-manager installation are
needed to use the MATLAB sources.

## Python equivalents

The Python translations use Python 3 and the packages listed in
`requirements.txt`. Install them from the repository root with:

```shell
python -m pip install -r requirements.txt
```

The MTEX EBSD demo is a separate workflow. Its Python counterpart uses the
optional `orix` package. Install it from the repository root with
`python -m pip install -r requirements-ebsd.txt`. It loads and plots crystal
maps in formats supported by orix; it does not port MTEX's interactive wizard,
grain reconstruction, or grain-boundary analysis. Input EBSD files are not
included.
