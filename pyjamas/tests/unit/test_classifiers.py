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

import gzip
import pickle

import numpy
import os
import pytest
import skimage

from pyjamas.pjscore import PyJAMAS
from pyjamas.rimage.rimml.classifier_types import classifier_types
from pyjamas.rimage.rimutils import rimutils
from pyjamas.rutils import RUtils
from pyjamas.rcallbacks.rcbimage import projection_types
import pyjamas.tests.unit.pjsfixtures as pjsfixtures

PyJAMAS_FIXTURE: PyJAMAS = PyJAMAS()
os.makedirs(pjsfixtures.TMP_DIR, exist_ok=True)
PyJAMAS_FIXTURE.options.cbSetCWD(pjsfixtures.TMP_DIR)


@pytest.mark.usefixtures("trainset_dir_fixture")
def test_cbCreateUNet(trainset_dir_fixture):
    net_params = {
        'classifier_type': classifier_types.UNET,
        'positive_training_folder': trainset_dir_fixture,
        'save_folder': os.path.join(pjsfixtures.TMP_DIR, "unet_test"),
        'train_image_size': (64, 64),
        'epochs': 3,
        'mini_batch_size': 2,
        'learning_rate': 0.001,
        'step_sz': (64, 64),
        'validation_split': 0.1,
        'erosion_width': 0,
        'early_stopper': {'active': True, 'kwargs': {'patience': 2}},
        'lr_scheduler': {'active': True, 'kwargs': {'patience': 2}},
        'model_checkpoint': {'active': True, 'kwargs': {'save_best_only': True}},
        'logging': {'active': True, 'kwargs': {}}
    }
    PyJAMAS_FIXTURE.classifiers.cbCreateUNet(net_params, wait_for_thread=True)
    assert os.path.exists(os.path.join(pjsfixtures.TMP_DIR, "unet_test", "logs"))
    assert os.path.exists(os.path.join(pjsfixtures.TMP_DIR, "unet_test", "ckpt_best.cfr"))
    assert os.path.exists(os.path.join(pjsfixtures.TMP_DIR, "unet_test", "ckpt_final.cfr"))


@pytest.mark.usefixtures("trainset_dir_fixture")
def test_cbCreateReSCUNet(trainset_dir_fixture):
    net_params = {
        'classifier_type': classifier_types.RESCUNET,
        'concatenation_level': 1,
        'positive_training_folder': trainset_dir_fixture,
        'save_folder': os.path.join(pjsfixtures.TMP_DIR, "rescunet_test"),
        'train_image_size': (64, 64),
        'epochs': 3,
        'mini_batch_size': 2,
        'learning_rate': 0.001,
        'step_sz': (64, 64),
        'validation_split': 0.1,
        'erosion_width': 0,
        'early_stopper': {'active': True, 'kwargs': {'patience': 2}},
        'lr_scheduler': {'active': True, 'kwargs': {'patience': 2}},
        'model_checkpoint': {'active': True, 'kwargs': {'save_best_only': True}},
        'logging': {'active': True, 'kwargs': {}}
    }
    PyJAMAS_FIXTURE.classifiers.cbCreateReSCUNet(net_params, wait_for_thread=True)
    assert os.path.exists(os.path.join(pjsfixtures.TMP_DIR, "rescunet_test", "logs"))
    assert os.path.exists(os.path.join(pjsfixtures.TMP_DIR, "rescunet_test", "ckpt_best.cfr"))
    assert os.path.exists(os.path.join(pjsfixtures.TMP_DIR, "rescunet_test", "ckpt_final.cfr"))
    PyJAMAS_FIXTURE.threadpool.start()

