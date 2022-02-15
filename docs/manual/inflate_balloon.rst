.. _inflate_balloon:

.. _PyJAMAS: https://bitbucket.org/rfg_lab/pyjamas/src/master/

.. _Balloons: https://scikit-image.org/docs/dev/api/skimage.segmentation.html#skimage.segmentation.morphological_geodesic_active_contour

================================
Balloon-based image segmentation
================================

Balloons_ (a.k.a. active contours or snakes) are a region-growing method useful to segment objects with bright boundaries. Briefly, a balloon begins as a small polygon (or even a point) defined inside the object to be segmented. The polygon grows under the influence of an inflation force, while trying to minimize an energy functional that depends on the value of the underlying pixels and the shape of the polygon. The energy of the balloon is minimized over bright pixels and when its shape is smooth and convex. To use balloons in PyJAMAS_:

#. Make sure that the objects to be segmented have bright boundaries in your image (*Invert image* and *Gradient* under the **Image** menu can be useful for this).

#. Activate the balloon mode using the *Balloon* option from the **Annotations** menu.

#. Click the mouse inside the object to be segmented. Maintain the mouse pressed to increase the balloon force (you will see it increasing in the status bar below your image).

#. Release the mouse:

    if the object is properly segmented, you are done.

    .. image:: ../images/track_seeds_cells.gif
        :width: 75%
        :align: center

    if no segmentation appears, you need a stronger balloon force, try again.

    .. image:: ../images/find_seeds_cells.gif
        :width: 75%
        :align: center

    if there is a polyline but it is not correct, you can delete it by right clicking on it, or you can try to inflate the polyline by clicking inside and generating a balloon force.

    .. image:: ../images/expand_propagate_cells.gif
        :width: 75%
        :align: center

#. If you would like to use the same balloon force for other objects, click inside and release the mouse while pressing *Shift*. This will automatically apply the last recorded balloon force.

    .. image:: ../images/propagate_seeds_cells.gif
        :width: 75%
        :align: center
