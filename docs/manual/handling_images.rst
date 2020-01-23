.. _handling_images:

.. _PyJAMAS: https://bitbucket.org/rfg_lab/pyjamas/src/master/

===============
Handling images
===============

#. To open a greyscale image (including multipage tiff files), use the *Load greyscale image ...* option from the **IO** menu.

#. To save the image currently open (not including annotations, but including any changes to the pixel values), use the *Save greyscale image ...* option from the **IO** menu.

#. To save the current image, including annotations, use *Save display ...* (single image) or *Export movie with annotations ...* (all images in a sequence) from the **IO** menu.

#. PyJAMAS_ provides options to rotate, flip, invert, and project images, or to play time-lapse sequences, using the corresponding options under the **Image** menu.

#. The option to *Undo image operation ...* reverts back to the previous image. By default, PyJAMAS_ will store the five most recent versions of the image currently open.
