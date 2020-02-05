.. _api:

.. _PyJAMAS: https://bitbucket.org/rfg_lab/pyjamas/src/master/

================
The PyJAMAS_ API
================

The PyJAMAS_ API can be invoked by creating a PyJAMAS object:

.. code-block:: python

   from pyjamas.pjscore import PyJAMAS
   pyjamas = PyJAMAS()

The **pyjamas** object contains a set of attributes that provide access to the PyJAMAS_ API.
The attributes and corresponding methods are

- `pyjamas.io`_
- pyjamas.annotations

pyjamas.io
==========

.. autoclass:: pyjamas.rcallbacks.rcbio.RCBIO
   :members:
