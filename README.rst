Engineering & Materials Science Functions (MATLAB/Python)
==========================================================

MATLAB and Python utilities for engineering and materials-science calculations,
including contact mechanics, material properties, and EBSD.

**Keywords:** MATLAB, Python, engineering, materials science, contact mechanics,
indentation, material properties, thin films, EBSD, numerical methods.

Overview
--------

The repository contains MATLAB source files and corresponding Python
implementations, organized by topic. Reference spreadsheets, figures, and
documents are included where used by examples.

Getting started
---------------

MATLAB
~~~~~~

From the repository root, add the function folders to the MATLAB path for the
current session::

   addpath(genpath(pwd))

The code was developed with MATLAB R2014a and R2015a. See
``REQUIREMENTS.md`` for compatibility notes and optional MATLAB dependencies.

Python
~~~~~~

Install the shared Python dependencies from the repository root::

   python -m pip install -r requirements.txt

Then import a module from the repository root, for example::

   from colorConversion.Hex2RGB import Hex2RGB
   print(Hex2RGB("#FF0000"))

The Python files are placed alongside their MATLAB counterparts. A few
filenames that are not valid Python module names have readable Python
alternatives. The EBSD example has separate optional dependencies; see
``REQUIREMENTS.md``.

Contents
--------

* ``colorConversion`` - RGB, HSV, HSL, CMYK, and hexadecimal conversions.
* ``crystalProperties`` - elastic and crystal-property calculations.
* ``electricalContact`` - thin-film conductivity and tunnel resistance.
* ``Gauss_distribution`` - Gaussian-distribution calculations.
* ``geometryIndenters`` - indenter geometry.
* ``mathematics`` - general mathematical utilities.
* ``mechanic`` - mechanics, multilayer strain, and thin-film cracking.
* ``mechanicalContact`` - indentation, contact mechanics, and tribometry.
* ``mtex_scripts`` - EBSD analysis examples.
* ``platesShells`` - plate and shell calculations.
* ``ruleMixtures`` - mixture-model calculations (Voigt/Reuss/VRH, Halpin-Tsai,
  Hashin, Hashin-Shtrikman bounds, Hirsch, Guth-Gold, and Vegard's law).
* ``temperatureConversion`` - temperature-unit conversions.

Notes
-----

The MTEX demo has a Python counterpart based on ``orix`` for loading and
visualizing supported EBSD files. MTEX's interactive wizard, grain
reconstruction, and grain-boundary analysis are not directly ported. Install
the optional Python dependency with::

   python -m pip install -r requirements-ebsd.txt

See ``REQUIREMENTS.md`` for MATLAB/Python dependency details and known limits.

License and attribution
-----------------------

See ``LICENSE`` for the project license. Third-party components may have
separate terms; for example, ``crystalProperties/ThirdPartyCode/plotxx`` has
its own license file. Written by David Mercier.
