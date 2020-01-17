.. _activate:

.. _pip: https://pip.pypa.io
.. _plugins: ./plugins.rst
.. _PyJAMAS: https://bitbucket.org/rfg_lab/pyjamas/src/master/
.. _Python: https://www.python.org/downloads/
.. _Shapely: https://www.lfd.uci.edu/~gohlke/pythonlibs/#shapely

===============================
Installing and running PyJAMAS_
===============================

1. Install Python_ 3.6 or 3.7. The installation of Python will also install pip.

      PyJAMAS uses type annotations internally to improve code readability. Type annotations provide a syntax to specify the data types of variables in Python_. Type annotations are only available from Python_ 3.6, and thus, PyJAMAS_ will not work with earlier Python_ versions. PyJAMAS_ also uses TensorFlow, a machine learning package, and recent TensorFlow versions do not work well with Python_ 3.8. PyJAMAS_ works with Python_ 3.6, but we recommend the use of Python_ 3.7. As the interfacing between Python_ and different packages is resolved, we will support Python_ versions greater than 3.7.

      Also, make sure to install a 64-bit version of Python_ (for compatibility with TensorFlow).

2. Download and install PyJAMAS_ by opening a terminal and typing:

   .. code-block:: shell

    $ python3 -m pip install --no-cache-dir pyjamas-rfglab

   pip_ is a package manager for Python. pip_ is typically installed with Python_, but you can also install pip_ following these instructions: https://pip.pypa.io/en/stable/installing/.

   After installing pip_, it is good practice to update it. To update pip_, open a terminal and type:

      .. code-block:: shell

        $ python3 –m pip install –upgrade pip

      substituting **python3** with the name of the Python_ executable (typically **python3** in MacOS and Linux, and **python** in Windows).

      **NOTE FOR WINDOWS USERS**

      PyJAMAS_ uses the package Shapely_ to represent geometrical objects, such as points or polygons. Shapely_ is automatically installed with PyJAMAS_ in MacOS and Linux. However, the installation needs to be done manually in Windows, after installing Python_ and pip_, and before installing PyJAMAS_.

      To install Shapely_, download the appropriate version from this site: https://www.lfd.uci.edu/~gohlke/pythonlibs/#shapely. For example, use Shapely‑1.6.4.post2‑cp37‑cp37m‑win_amd64.whl for a 64-bit machine running Python 3.7.

      Open a terminal and navigate to the folder that contains the downloaded .whl file using the cd command.

      Complete the installation of Shapely by typing:

   .. code-block:: shell

        $ python -m pip install Shapely‑1.6.4.post2‑cp37‑cp37m‑win_amd64.whl

   substituting the downloaded file name as appropriate.


3. To run PyJAMAS_, open a terminal and type:

.. code-block:: shell

        $ pyjamas

4. The code for PyJAMAS can be found in the PyJAMAS folder under the Python site packages
(e.g. /usr/local/lib/python3.7/site-packages in MacOS). The location of the source code is important to extend PyJAMAS
using plugins_. Alternatively, you can download the PyJAMAS source code from:
https://bitbucket.org/rfg_lab/pyjamas/src/master/.

5.	PyJAMAS can be run from the source code by opening a terminal, navigating to the folder that contains the source code, and typing:

.. code-block:: shell

        $ python3 pjscore.py

