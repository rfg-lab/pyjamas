.. _segmentation_supervised_classifiers:

.. _PyJAMAS: https://bitbucket.org/rfg_lab/pyjamas/src/master/

================================================
Object segmentation using supervised classifiers
================================================

Supervised machine learning classifiers can detect cellular or subcellular structures with characteristic shape or intensity features. Supervised classifiers must be “trained” to detect the target structure using sample images. Binary classifiers determine whether the target structure is present or not in an image. The training dataset for supervised, binary classifiers consists of a set of sample images of the structure to be detected (positive training set); and a group of images that does not contain the target structure (negative set). Based on specific features (morphology, brightness, etc.) of the training images, and differences in feature values across the positive and negative datasets, binary classifiers can determine whether the target structure is present or not at each pixel of a test image.

#. Creating training sets

   a. Open a greyscale image or time-lapse sequence that includes examples of the structure to be detected (e.g. cell nuclei).

   b. Set the working folder using *Set working folder ...* under the **Options** menu. Training images will be automatically saved into the working folder.

   c. Draw a rectangle around one of the structures to be segmented. Record the dimensions of the rectangle drawn from the status bar at the bottom of the PyJAMAS_ window (see Note 18).

   d. Save the region of the image within the rectangle using *Save greyscale image in polygon ...* from the **IO** menu (see Note 19).

   e. Move the rectangle to a different instance of the target structure using the *Move polyline* option from the **Annotations** menu. Click and drag the rectangle to the desired position. The cursors can be used to further refine the position of the rectangle.

   f. Repeat steps 3 and 4 until you have a collection of images of the structure to be segmented (see Note 20). These images constitute the positive training set.

   g. Create a negative training set by repeating steps 2-6, using images with the same dimensions as the images in the positive training set. To create a negative training set, select image regions that do not contain the structures to be detected.

   h. (Optional) Create a training set for hard negative mining, using large images that do not contain the structure to be segmented. Hard negative mining reduces false positives. After training the classifier, images in the hard negative set are scanned to detect the structures to be segmented. As hard negative images do not contain the target structure, any detections are false positives. In such cases, the subregions that were mistakenly labeled as target structures are added to the negative training set, and training is repeated.

#. Training a classifier

   a. Select a classifier to be trained (logistic regression model or support vector machine) from the **Image**, **Classifiers** menu.

   b. Fill in the parameter values to train the selected classifier:

      * **project files**: include the paths to the folders containing positive, negative, and hard negative (if any) training sets.

      * **training image size**: the width and height of the images used in the positive and negative sets.

      * **image step size**: number of pixel rows and columns to skip when scanning test images for target structures (see Note 21).

      * **image features**: select *histogram of gradients* (see Note 22).

      * classifier-specific parameters (see Notes 23 and 24).

   c. Select *OK* and wait for the classifier to be trained. A message on the status bar will indicate training completion.

   d. Save the trained classifier using the *Save current classifier ...* option from the **IO** menu.

   e. Classifiers can be loaded using the *Load classifier ...* option from the **IO** menu.

#. Using a classifier

   a. To detect structures in an image using a classifier, open the image and make sure to train a classifier or load a trained classifier.

   b. Select *Apply classifier ...* from the **Image**, **Classifiers** menu, and choose the slices to apply the classifier to.

   c. PyJAMAS_ will add a rectangle annotation around each of the objects detected by the classifier. Each structure will be detected multiple times.

   d. Remove redundant annotations using *Non-maximum suppression ...* from the **Image**, **Classifiers** menu (see Note 25).

   e. Rectangle annotations can also be interactively removed (see 3.3).

   f. If you want to apply watershed-based segmentation to the detected structures, select *Segment detected objects ...* from the **Image**, **Classifiers** menu. This option will place a seed at the center of the rectangle annotation and segment the object using the watershed algorithm (see Note 26).

   g. Rectangles bounding structures that are not properly segmented can be removed and segmented using the LiveWire algorithm (see 3.3).
