.. _api:

.. _PyJAMAS: https://bitbucket.org/rfg_lab/pyjamas/src/master/

================
The PyJAMAS_ API
================

The PyJAMAS_ API can be invoked by creating a PyJAMAS object:

.. code-block:: python

   from pyjamas.pjscore import PyJAMAS
   pjs = PyJAMAS()

The **pjs** object contains a set of attributes that provide access to the PyJAMAS_ API.
The attributes are instances of different submodules in the pyjamas.rcallbacks package.
The attributes are:

- `pjs.io`_
- `pjs.annotations`_

The methods included in each attribute are described below.

pjs.io
======

.. autoclass:: pyjamas.rcallbacks.rcbio.RCBIO
   :members:

pjs.annotations
===============

.. autoclass:: pyjamas.rcallbacks.rcbannotations.RCBAnnotations
   :members:
