.. _activate:

==================
Installing PyJAMAS
==================

.. _Anaconda: https://www.anaconda.com/distribution/#download-section

1.  Install Anaconda_. Anaconda_ is a scientific Python distribution. If you install an Anaconda_ distribution with a Python version greater than  3.6.8, you will need to downgrade your Python. PyJAMAS uses some tools from TensorFlow, a machine learning package, and TensorFlow does not work well with Python >= 3.7. To downgrade your Python version in a virtual environment (isolated from the rest of your machine such your Ananconda install is safe), first complete the Anaconda_ installation. Open a terminal/command prompt window and use the cd command to change to a folder where you can save the virtual environment. For example, type:


    .. code-block:: shell

        $ cd /Users/adalovelace/code/

    In the same terminal, type:

    .. code-block:: shell

        $ conda create –name py368 python=3.6.8

    Activate the new Python environment by typing:

    .. code-block:: shell

        $ conda activate py368

    The new environment will need to be activated each time a new terminal window is opened to run PyJAMAS.


2.  Download and install PyJAMAS by opening a terminal and typing:


    .. code-block:: shell

        $ pip install pyjamas-rfglab


    pip is the package installer for Python. If the pip command causes an error message, you may need to install it. You can install pip directly from the terminal, using the following command:

    .. code-block:: shell

        $ sudo easy_install pip
