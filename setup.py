"""
    PyJAMAS is Just A More Awesome Siesta
    Copyright (C) 2018  Rodrigo Fernandez-Gonzalez (rodrigo.fernandez.gonzalez@utoronto.ca)

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

""" See this to build an executable:
https://setuptools.readthedocs.io/en/latest/setuptools.html#eggsecutable-scripts"""

"""Building the package:
python setup.py sdist bdist_wheel #  build_sphinx
python -m twine upload dist/*

or

python -m twine upload --repository-url https://test.pypi.org/legacy/ dist/*
python -m pip install -i https://test.pypi.org/simple/ pyjamas-rfglab

# To install, open a new terminal (not within pycharm) and do:
python -m pip uninstall pyjamas-rfglab
python -m pip install pyjamas-rfglab

# Building the app:
MacOS: pyinstaller -n pyjamas --hidden-import="pyjamas.rplugins.base" --hidden-import="skimage.filters.thresholding" --hidden-import="skimage.filters.edges" --hidden-import="sklearn.utils._typedefs" --add-data="pyjamas/pyjamas.tif:." --noconsole --icon=pyjamas/pyjamas.ico pyjamas/pjscore.py
       You can also add the version number in pyjamas.spec as here (https://pyinstaller.org/en/stable/spec-files.html#spec-file-options-for-a-macos-bundle) and rerun pyinstaller pyjamas.spec
       Then use DMG Canvas with the dist/pyjamas.dmgCanvas template to generate a dmg file: dmgcanvas pyjamas.dmgCanvas pyjamas.dmg
Windows: pyinstaller.exe -n pyjamas --hidden-import="pyjamas.rplugins.base" --hidden-import="skimage.filters.thresholding" --hidden-import="skimage.filters.edges" --hidden-import="sklearn.utils._typedefs" --add-data=".\pyjamas\pyjamas.tif;.\" --noconsole --icon=.\pyjamas\pyjamas.ico --onefile .\pyjamas\pjscore.py
         Then compress the executable into a .zip file and use NSIS>Installer based on .ZIP file with C:\Program Files\pyjamas as the default folder.

To fill in the install_requires field below, try pipreqs pyjamas from the src/pyjamas folder.
NOTE: When installing a package from testPyPI, the dependencies are also installed from there.
So you will get package not found errors.

NOTE 2: Windows installation should be after installing CONDA, and "conda install shapely=1.6.4". This also installs
geos (C library used by shapely) 3.7.1. Unfortunately geos is only available up to version 0.2.1 in pypi.
Alternatively, there are shapely wheels at http://www.lfd.uci.edu/~gohlke/pythonlibs/#shapely. 
"""

import os
import setuptools
import sys

# from sphinx.setup_command import BuildDoc

from pyjamas.pjscore import PyJAMAS


with open("README.md", "r") as fh:
    long_description: str = fh.read()

bin_path: str = os.path.dirname(sys.executable)
# The interpreter needs to be modified to use pythonw, not python (this is a windowed app!!!).
interpreter_name: str = 'pythonw'
shebang: str = '#!/usr/bin/env '
sys.executable = os.path.join(bin_path, interpreter_name)
name = "pyjamas-rfglab"
description = "PyJAMAS is Just A More Awesome SIESTA"

version = PyJAMAS.__version__

# Build pyjamas.
# changes in install_requires should also be updated in docs/conf.py
setuptools.setup(
    name=name,
    version=version,
    author="Rodrigo Fernandez-Gonzalez",
    author_email="rodrigo.fernandez.gonzalez@utoronto.ca",
    description=description,
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://bitbucket.org/rfg_lab/pyjamas",
    packages=setuptools.find_packages(),
    include_package_data=True,
    classifiers=[
        "Programming Language :: Python :: 3.8",
        "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
        "Operating System :: OS Independent",
    ],
    install_requires=["ipywidgets>=7.6.5",
                      "joblib>=1.1.0", "lxml>=4.7.1", "matplotlib>=3.5.0", "nbformat>=5.1.3",
                      "networkx==2.6.3",
                      "numpy>=1.19.5", "opencv-python-headless>=4.5.1",
                      "pandas>=1.3.5", "pyqt5>=5.15.2", "scikit-image>=0.18.3", "scikit-learn>=1.0.2",
                      "scipy>=1.7.1", "seaborn>=0.11.2", "setuptools>=58.0.4", "shapely>=1.7.1",
                      "tensorflow>=2.6.0"],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'pyjamas=pyjamas.pjscore:main'
        ]
    }
)

# Build sphinx docs.
# If this block is not commented, pip install does not create an executable.
# setuptools.setup(
#     name=name,
#     version=version,
#     author="Negar Balaghi and Rodrigo Fernandez-Gonzalez",
#     author_email="rodrigo.fernandez.gonzalez@utoronto.ca",
#     description=description,
#     long_description=long_description,
#     long_description_content_type="text/markdown",
#     url="https://bitbucket.org/rfg_lab/pyjamas",
#     cmdclass={'build_sphinx': BuildDoc},
#     command_options={
#         'build_sphinx': {
#             'project': ('setup.py', 'PyJAMAS'),
#             'version': ('setup.py', version),
#             'build_dir': ('setup.py', './build/docs'),
#         }
#     },
# )
