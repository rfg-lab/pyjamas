.. _installation:

.. _anaconda: https://www.anaconda.com/
.. _homebrew: https://brew.sh/
.. _ipywidgets: https://ipywidgets.readthedocs.io/en/latest/user_install.html
.. _Jupyter: https://jupyter.org/
.. _mamba: https://mamba.readthedocs.io/en/latest/installation.html
.. _conda: https://docs.conda.io/en/latest
.. _Nodejs: https://nodejs.org/
.. _pip: https://pip.pypa.io
.. _PyJAMAS: https://bitbucket.org/rfg_lab/pyjamas/src/master/
.. _PyQt6: https://www.riverbankcomputing.com/software/pyqt/
.. _pypi: https://pypi.org
.. _Python: https://www.python.org/downloads/
.. _uv: https://github.com/astral-sh/uv
.. _venv: https://docs.python.org/3/library/venv.html
.. _virtualenv: https://virtualenv.pypa.io/

============
Installation
============

Follow the steps below to install PyJAMAS_.

#. Install Python_ 3.10-3.13.

#. We strongly recommend managing your PyJAMAS_ installation using uv_ (if you do not have uv_, download and install it).

#. Virtual environments allow isolation of Python_ packages, preventing interference and incompatibilities between different package dependencies and versions thereof. The easiest way to install PyJAMAS_ creating a self-contained installation that automatically (and transparently!!) opens and closes a virtual environment each time that you run PyJAMAS_ is with:

   .. code-block:: bash

    $ uv tool install pyjamas-rfglab

#. Alternatively, you can create a virtual environment with uv_ (but also with conda_, venv_, virtualenv_, etc.):

   .. code-block:: bash

    $ uv venv envpyjamas --python 3.11

   substituting *3.11* with the version of the Python_ interpreter that you would like to use, and *envpyjamas* with the path of the folder that will store the virtual environment. Note that the folder will be created if it did not exist.

   Next, activate the environment. In MacOS or Linux, use:

   .. code-block:: bash

     $ source envpyjamas/bin/activate

   and in Windows (please note that we **STRONGLY** recommend using the Windows Subsystem for Linux--WSL2--, and then you can follow the Linux instructions and be saved from a world of pain):

   .. code-block:: bash

    $ envpyjamas\\Scripts\\activate

#. Download and install PyJAMAS_:

   .. code-block:: bash

    $ uv pip install pyjamas-rfglab

   Or if you are using not using uv_ (see below):

   .. code-block:: bash

    $ python -m pip install pyjamas-rfglab

==========
Using GPUs
==========

PyJAMAS_ supports the use of the GPU on Mac Silicon chips. You just need to install tensorflow-metal:

.. code-block:: bash

 $ python -m pip install tensorflow-metal

PyJAMAS_ also supports CUDA-enabled GPUs in Windows. Please, check here (https://tensorflow.org/install/gpu) for instructions on how to configure your system. Briefly:

a. Download and install the NVIDIA GPU drivers (https://www.nvidia.com/drivers).

b. Download and install the CUDA Toolkit (https://developer.nvidia.com/cuda-toolkit-archive).

c. Download and install the cuDNN SDK (https://developer.nvidia.com/cudnn and https://docs.nvidia.com/deeplearning/cudnn/install-guide/index.html).

================
Running PyJAMAS_
================

To run PyJAMAS_, open a terminal and type:

.. code-block:: bash

 $ pyjamas

PyJAMAS_ can be run from the source code (which can be downloaded at https://bitbucket.org/rfg_lab/pyjamas) by opening a terminal, navigating to the folder that contains the code, and typing:

.. code-block:: bash

 $ python -m pyjamas.pjscore

--------------
Known problems
--------------

**GENERAL**

- The analysis of image batches in PyJAMAS_ can generate interactive Jupyter_ notebooks. Interactivity in Jupyter_ notebooks relies on ipywidgets_, a package installed with PyJAMAS_. Please, check the ipywidgets_ documentation if you have issues with interactivity in notebooks (e.g. there are no interactive features). Most often the following steps are sufficient to fix any issues:

  a. Download and install the Nodejs_ JavaScript runtime.

  b. Open a new terminal and execute the following command for JupyterLab:

  .. code-block:: bash

   $ jupyter labextension install @jupyter-widgets/jupyterlab-manager

  or this one for Jupyter Notebook:

  .. code-block:: bash

   $ jupyter nbextension enable --py widgetsnbextension

  c. Reopen your Jupyter_ server.


**MACOS**

- PyJAMAS_ uses PyQt6_ to create a cross-platform user interface, but PyQt6_ does not play well with MacOS Catalina or earlier MacOS versions. If you are using an old MacOS and cannot upgrade, you can still use the last version of PyJAMAS_ written with PyQt5:

.. code-block:: bash

 $ python -m pip install pyjamas-rfglab==2023.8.0


**WINDOWS**

- CUDA and cuDNN are picky with the version of each other that they talk to. If PyJAMAS_ displays an error that cusolver64_10.dll is not found:

  a. Go to the folder C:\\Program Files\\NVIDIA GPU Computing Toolkit\\CUDA\\V11.2\\bin (replacing V11.2 by whichever version you installed).

  b. Create a copy of the file cusolver64_11.dll.

  c. Rename the copy as cusolver64_10.dll.

- Import skimage can cause the following error: "ImportError: DLL load failed while importing _rolling_ball_cy: The specified module could not be found.". To fix the error:

  a. The error is caused because the system is missing the Microsoft C and C++ runtime libraries. These libraries are required by many applications built by using Microsoft C and C++ tools.

  b. Download and install the Microsoft C and C++ runtime libraries by running vcredist_x64.exe (https://docs.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170).


**LINUX**

- In Linux systems, you will need permissions to install PyJAMAS_ globally. To restrict the PyJAMAS_ installation to the current user, install it with:

.. code-block:: bash

 $ python –m pip install --user --no-cache-dir -U pyjamas-rfglab
