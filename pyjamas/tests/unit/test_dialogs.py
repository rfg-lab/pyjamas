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
# coverage run -m pytest -s
# or if you want to include branches:
# coverage run --branch -m pytest
# followed by:
# coverage report -i

# without these two instructions, pytest seg-faults with "Garbage-collecting" as the error message when running test_cbBatchMeasure
import gc
gc.disable()

from PyQt6 import QtWidgets

from pyjamas.pjscore import PyJAMAS
from pyjamas.rutils import RUtils
import pyjamas.dialogs as pjs_dialogs

PyJAMAS_FIXTURE: PyJAMAS = PyJAMAS()

def test_dialogAdjustContrast():
    curr_pix_percentiles = PyJAMAS_FIXTURE.min_pix_percentile, PyJAMAS_FIXTURE.max_pix_percentile

    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.adjustcontrast.AdjustContrastDialog(PyJAMAS_FIXTURE)
        thedialog.setupUi(dialog_widget, 10, 90)
        thedialog.accept()

        parameters = thedialog.parameters()
        min_percentile = parameters.get('min_percentile')
        max_percentile = parameters.get('max_percentile')

        pjs.min_pix_percentile = min_percentile
        pjs.max_pix_percentile = max_percentile

        assert pjs.min_pix_percentile == 10
        assert pjs.max_pix_percentile == 90

    assert PyJAMAS_FIXTURE.min_pix_percentile == curr_pix_percentiles[0]
    assert PyJAMAS_FIXTURE.max_pix_percentile == curr_pix_percentiles[1]

def test_dialogBatchAnalysis():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.batchanalysis.BatchMeasureDialog()
        thedialog.setupUi(dialog_widget)
        dialog_widget.accept()

        parameters = thedialog.parameters()
        assert RUtils.compare_dicts(parameters, pjs.batch._default_batchmeasure_parameters())

def test_dialogReSCUNetDialog():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.rescuneuralnet.ReSCUNetDialog()
        thedialog.setupUi(dialog_widget)
        dialog_widget.accept()
        assert thedialog.parameters()

def test_dialogNeuralNetDialog():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.neuralnet.NeuralNetDialog()
        thedialog.setupUi(dialog_widget)
        dialog_widget.accept()
        assert thedialog.parameters()

def test_dialogSVMDialog():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.svm.SVMDialog()
        thedialog.setupUi(dialog_widget)
        dialog_widget.accept()
        assert thedialog.parameters()

def test_dialogLRDialog():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.logregression.LRDialog()
        thedialog.setupUi(dialog_widget)
        dialog_widget.accept()
        assert thedialog.parameters()
