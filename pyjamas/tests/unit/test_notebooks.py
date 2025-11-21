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

# tests for image menu
# for coverage, run:
# coverage run -m pytest
# or if you want to include branches:
# coverage run --branch -m pytest
# followed by:
# coverage report -i

import numpy
import os
import keras

from pyjamas.pjscore import PyJAMAS
import pyjamas.tests.unit.pjsfixtures as pjsfixtures
import pyjamas.notebooks.unet_colab_notebook as unet_nb
import pyjamas.notebooks.rescunet_colab_notebook as rescunet_nb
from pyjamas.rimage.rimml.rimunet import UNet
from pyjamas.rimage.rimml.rimrescunet import ReSCUNet

os.makedirs(pjsfixtures.TMP_DIR, exist_ok=True)

"""
Some very simple tests to ensure that the neural net notebook functions are giving the same answers as the PyJAMAS code.
"""


def test_unet_notebook_weight_map():
    if not callable(getattr(unet_nb, 'weight_map', None)):
        raise AttributeError("Could not import function from marimo notebook. Ensure the function is correctly defined"
                             "according to the criteria here: https://docs.marimo.io/guides/reusing_functions/")
    test_im = numpy.zeros([5, 5])
    test_im[2, 2] = 1
    assert numpy.array_equal(unet_nb.weight_map(test_im), UNet.weight_map(test_im))


def test_unet_notebook_loss():
    if not callable(getattr(unet_nb, 'pixelwise_loss', None)):
        raise AttributeError("Could not import function from marimo notebook. Ensure the function is correctly defined"
                             "according to the criteria here: https://docs.marimo.io/guides/reusing_functions/")
    test_target = numpy.zeros([5, 5])
    test_output = numpy.zeros([5, 5])
    test_output[2, 2] = 1
    test_target, test_output = keras.ops.convert_to_tensor(test_target, numpy.float32), keras.ops.convert_to_tensor(test_output, numpy.float32)
    assert numpy.array_equal(unet_nb.pixelwise_loss(test_target, test_output),
                             UNet.pixelwise_loss(test_target, test_output))


def test_rescunet_notebook_weight_map():
    if not callable(getattr(rescunet_nb, 'weight_map', None)):
        raise AttributeError("Could not import function from marimo notebook. Ensure the function is correctly defined"
                             "according to the criteria here: https://docs.marimo.io/guides/reusing_functions/")
    test_im = numpy.zeros([5, 5])
    test_im[2, 2] = 1
    assert numpy.array_equal(rescunet_nb.weight_map(test_im), ReSCUNet.weight_map(test_im))


def test_rescunet_notebook_loss():
    if not callable(getattr(rescunet_nb, 'pixelwise_loss', None)):
        raise AttributeError("Could not import function from marimo notebook. Ensure the function is correctly defined"
                             "according to the criteria here: https://docs.marimo.io/guides/reusing_functions/")
    test_target = numpy.zeros([5, 5])
    test_output = numpy.zeros([5, 5])
    test_output[2, 2] = 1
    test_target, test_output = keras.ops.convert_to_tensor(test_target, numpy.float32), keras.ops.convert_to_tensor(test_output, numpy.float32)
    assert numpy.array_equal(rescunet_nb.pixelwise_loss(test_target, test_output),
                             ReSCUNet.pixelwise_loss(test_target, test_output))