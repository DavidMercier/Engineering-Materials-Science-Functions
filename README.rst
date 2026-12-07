MATLAB Functions
===============

A collection of MATLAB functions and scripts for engineering and materials
science calculations, including contact mechanics, mechanics, crystal
properties, color conversion, temperature conversion, and rule of mixtures.
The folders also contain reference spreadsheets, figures, and documents used
by some of the examples.

Getting started
---------------

1. Install MATLAB. The code was developed with MATLAB R2014a and R2015a; see
   ``REQUIREMENTS.md`` for dependency details and compatibility notes.
2. In MATLAB, change the current folder to this repository and add its
   subfolders to the path for the current session::

      addpath(genpath(pwd))

3. Browse the category folders and call the function you need. Some scripts
   open figures or interactively prompt for input. The ``mtex_scripts`` demo
   requires MTEX and EBSD data; it is not needed for the other folders.

Python equivalents
------------------

Python versions of the MATLAB files are provided alongside the originals as
``.py`` files. Install their shared dependencies from the repository root::

   python -m pip install -r requirements.txt

The Python modules use Python-friendly function names. A small number of
MATLAB filenames that are not valid Python module names use a readable
alternative; see the module filenames in each folder. The EBSD example has
separate Python-specific requirements documented in ``REQUIREMENTS.md``.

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
* ``mtex_scripts`` - EBSD analysis examples using MTEX.
* ``platesShells`` - plate and shell calculations.
* ``ruleMixtures`` - mixture-model calculations.
* ``temperatureConversion`` - temperature-unit conversions.

Requirements
------------

See ``REQUIREMENTS.md`` for MATLAB release information, optional dependencies,
and notes about the example scripts.

License
-------

The repository includes a ``LICENSE`` file. Third-party components may have
their own license terms; for example, see
``crystalProperties/ThirdPartyCode/plotxx/license.txt``.

Author
------

David Mercier - david9684@gmail.com
