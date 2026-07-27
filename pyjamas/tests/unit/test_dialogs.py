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

from pygments.lexer import default

from pyjamas import rcallbacks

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

        parameters = {
            'folders': pjs_dialogs.batchanalysis.BatchMeasureDialog.dirs,
            'analyze_flag': pjs_dialogs.batchanalysis.BatchMeasureDialog.analyze_flag,
            'analysis_filename_appendix': pjs_dialogs.batchanalysis.BatchMeasureDialog.analysis_filename_appendix,
            'analysis_extension': pjs_dialogs.batchanalysis.BatchMeasureDialog.analysis_extension,
            'save_results': pjs_dialogs.batchanalysis.BatchMeasureDialog.save_results,
            'script_filename_appendix': pjs_dialogs.batchanalysis.BatchMeasureDialog.script_filename_appendix,
            'results_folder': pjs_dialogs.batchanalysis.BatchMeasureDialog.results_folder,
            'intensity_flag': pjs_dialogs.batchanalysis.BatchMeasureDialog.intensity_flag,
            'image_extension': pjs_dialogs.batchanalysis.BatchMeasureDialog.image_extension,
            'normalize_intensity_flag': pjs_dialogs.batchanalysis.BatchMeasureDialog.normalize_intensity_flag,
            't_res': 2.7,
            'xy_res': 1.8,
            'index_time_zero': 5,
            'names': pjs_dialogs.batchanalysis.BatchMeasureDialog.group_labels,
            'err_style_value': pjs_dialogs.batchanalysis.BatchMeasureDialog.err_style_value,
            'plot_style_value': pjs_dialogs.batchanalysis.BatchMeasureDialog.plot_style_value,
            'brush_sz': 11,
        }

        thedialog.setupUi(dialog_widget, parameters)
        dialog_widget.accept()

        assert thedialog.parameters().get('t_res') == 2.7 and thedialog.parameters().get('xy_res') == 1.8 and \
        thedialog.parameters().get('index_time_zero') == 5 and thedialog.parameters().get('brush_sz') == 11

def test_dialogReSCUNetDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.rescuneuralnet.ReSCUNetDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogNeuralNetDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.neuralnet.NeuralNetDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogSVMDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.svm.SVMDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogLRDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.logregression.LRDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogNonMaxDialog():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.nonmax_suppr.NonMaxDialog(pjs)
        thedialog.setupUi(dialog_widget)
        dialog_widget.accept()

        default_parameters = {'max_num_objects': pjs_dialogs.nonmax_suppr.NonMaxDialog.max_num_objects,
                'prob_threshold': pjs_dialogs.nonmax_suppr.NonMaxDialog.prob_threshold,
                'iou_threshold': pjs_dialogs.nonmax_suppr.NonMaxDialog.iou_threshold}

        assert RUtils.compare_dicts(thedialog.parameters(), default_parameters)

        thedialog = pjs_dialogs.nonmax_suppr.NonMaxDialog(pjs)
        thedialog.setupUi(dialog_widget, iou_threshold_arg=0.33)
        dialog_widget.accept()

        assert thedialog.parameters().get('iou_threshold') == 0.33


def test_dialogFindSeedsDialog():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.findseeds.FindSeedsDialog(pjs)
        thedialog.setupUi(dialog_widget)
        dialog_widget.accept()

        default_parameters = {
            'first': pjs_dialogs.findseeds.FindSeedsDialog.FIRST_SLICE,
            'last': pjs_dialogs.findseeds.FindSeedsDialog.LAST_SLICE,
            'sigma': rcallbacks.rcbimage.RCBImage.DEFAULT_SMOOTHING_SIGMA,
            'window_size': rcallbacks.rcbimage.RCBImage.DEFAULT_WINDOW_SZ,
            'binary_dilation_number': rcallbacks.rcbimage.RCBImage.DEFAULT_BINARY_DILATIONS,
            'min_distance_transform': rcallbacks.rcbimage.RCBImage.DEFAULT_MINIMUM_DISTANCE_TRANSFORM,
            'preview': rcallbacks.rcbimage.RCBImage.DEFAULT_PREVIEW,
        }
        assert RUtils.compare_dicts(thedialog.parameters(), default_parameters)

        thedialog = pjs_dialogs.findseeds.FindSeedsDialog(pjs)
        thedialog.setupUi(dialog_widget, gaussian_sigma = 10.)
        dialog_widget.accept()

        assert thedialog.parameters().get('sigma') == 10.

def test_dialogExpandSeedsDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.expandseeds.ExpandSeedsDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()

    default_parameters = {
        'first': pjs_dialogs.expandseeds.ExpandSeedsDialog.firstSlice,
        'last': pjs_dialogs.expandseeds.ExpandSeedsDialog.lastSlice,
        'sigma': pjs_dialogs.expandseeds.ExpandSeedsDialog.gaussianSigma,
    }

    assert RUtils.compare_dicts(thedialog.parameters(), default_parameters)

    thedialog = pjs_dialogs.expandseeds.ExpandSeedsDialog()
    thedialog.setupUi(dialog_widget, gaussian_sigma=5.)
    dialog_widget.accept()

    assert thedialog.parameters().get('sigma') == 5.

def test_dialogPropagateSeedsDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.propagateseeds.PropagateSeedsDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()

    default_parameters = {
        'first': pjs_dialogs.propagateseeds.PropagateSeedsDialog.firstSlice,
        'last': pjs_dialogs.propagateseeds.PropagateSeedsDialog.lastSlice,
        'xcorr_win_sz': pjs_dialogs.propagateseeds.PropagateSeedsDialog.window_size,
    }

    assert RUtils.compare_dicts(thedialog.parameters(), default_parameters)

    thedialog = pjs_dialogs.propagateseeds.PropagateSeedsDialog()
    thedialog.setupUi(dialog_widget, xcorrwinsz=117)
    dialog_widget.accept()

    assert thedialog.parameters().get('xcorr_win_sz') == 117


def test_dialogExpandNPropagateSeedsDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.expandnpropagateseeds.ExpandNPropagateSeedsDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()

    default_parameters = {
        'first': pjs_dialogs.expandnpropagateseeds.ExpandNPropagateSeedsDialog.firstSlice,
        'last': pjs_dialogs.expandnpropagateseeds.ExpandNPropagateSeedsDialog.lastSlice,
        'sigma': pjs_dialogs.expandnpropagateseeds.ExpandNPropagateSeedsDialog.gaussianSigma,
        'xcorr_win_sz': pjs_dialogs.expandnpropagateseeds.ExpandNPropagateSeedsDialog.window_size,
    }

    assert RUtils.compare_dicts(thedialog.parameters(), default_parameters)

    thedialog = pjs_dialogs.expandnpropagateseeds.ExpandNPropagateSeedsDialog()
    thedialog.setupUi(dialog_widget, gaussian_sigma=12., xcorrwinsz=117)
    dialog_widget.accept()

    assert thedialog.parameters().get('xcorr_win_sz') == 117 and thedialog.parameters().get('sigma') == 12.

def test_dialogFindPunctaDialog():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.findpuncta.FindPunctaDialog(pjs)
        thedialog.setupUi(dialog_widget)
        dialog_widget.accept()

        default_parameters = {
            'first_slice': pjs_dialogs.findpuncta.FindPunctaDialog.first_slice,
            'last_slice': pjs_dialogs.findpuncta.FindPunctaDialog.last_slice,
            'mean_filter_width': pjs_dialogs.findpuncta.FindPunctaDialog.mean_filter_width,
            'difference_threshold': pjs_dialogs.findpuncta.FindPunctaDialog.difference_threshold,
            'max_size_merge': pjs_dialogs.findpuncta.FindPunctaDialog.max_size_merge,
        }
        assert RUtils.compare_dicts(thedialog.parameters(), default_parameters)

        thedialog = pjs_dialogs.findpuncta.FindPunctaDialog(pjs)
        thedialog.setupUi(dialog_widget, mean_filter_width=15, max_size_merge=66)
        dialog_widget.accept()

        assert thedialog.parameters().get('mean_filter_width') == 15 and thedialog.parameters().get('max_size_merge') == 66

def test_dialogMeasurePolyDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.measurepoly.MeasurePolyDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()

    default_parameters = {
        'path': pjs_dialogs.measurepoly.MeasurePolyDialog.savepath,
        'first': pjs_dialogs.measurepoly.MeasurePolyDialog.firstSlice,
        'last': pjs_dialogs.measurepoly.MeasurePolyDialog.lastSlice,
        'area': pjs_dialogs.measurepoly.MeasurePolyDialog.area,
        'perimeter': pjs_dialogs.measurepoly.MeasurePolyDialog.perimeter,
        'pixels': pjs_dialogs.measurepoly.MeasurePolyDialog.pixels,
        'image': pjs_dialogs.measurepoly.MeasurePolyDialog.image,
    }

    assert RUtils.compare_dicts(thedialog.measurements(), default_parameters)

    thedialog = pjs_dialogs.measurepoly.MeasurePolyDialog()
    thedialog.setupUi(dialog_widget, savepath='/test')
    dialog_widget.accept()

    assert thedialog.measurements().get('path') == '/test'


def test_dialogBatchFlatFieldCorrectionDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.batchflatfield.BatchFlatFieldCorrectionDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogBatchResizeDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.batchresize.BatchResizeDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogBatchProjectConcatenateDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.batchprojectconcat.BatchProjectConcatenateDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogConfigureKeyBindingDialog():
    with PyJAMAS_FIXTURE as pjs:
        dialog_widget = QtWidgets.QDialog()
        thedialog = pjs_dialogs.configurekeybindingsdialog.ConfigureKeyBindingsDialog()
        thedialog.setupUi(dialog_widget, pjs.get_key_bindings())
        dialog_widget.accept()
        assert thedialog.parameters()

def test_dialogTimePointsDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.timepoints.TimePointsDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()

    default_parameters = (1, 1)

    assert thedialog.parameters() == default_parameters

    thedialog.setupUi(dialog_widget, firstslice=3, lastslice=5)
    dialog_widget.accept()

    assert thedialog.parameters() == (3, 5)


def test_dialogClassifierTypeDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.classifiertype.ClassifierTypeDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogFootPrintDialog():
    dialog_widget = QtWidgets.QDialog()
    thedialog = pjs_dialogs.footprintdialog.FootprintDialog()
    thedialog.setupUi(dialog_widget)
    dialog_widget.accept()
    assert thedialog.parameters()

def test_dialogTextDialog():
    thedialog = pjs_dialogs.textdialog.TextDialog("message", "title")
    thedialog.ok_button()
    assert thedialog.parameters() == "message"

def test_dialogTextEditDialog():
    thedialog = pjs_dialogs.texteditdialog.TextEditDialog("message", "title")
    thedialog.ok_button()
    assert thedialog.parameters()=="message"

