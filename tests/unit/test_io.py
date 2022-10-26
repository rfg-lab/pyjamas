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

# tests for io module
# for coverage, run:
# coverage run -m pytest
# coverage report -i

import gzip
import os.path
import pickle
from typing import Tuple

import cv2
import numpy
import pytest
import skimage
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC

from pyjamas.external.pascal_voc_io import PascalVocReader
from pyjamas.pjscore import PyJAMAS
from pyjamas.rutils import RUtils

FIXTURE_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/unit/fixtures/'
IMAGE_FIXTURE: str = 'image.tif'
CLASSIFIER_FIXTURE: Tuple[str] = ('classifier_lr.cfr', 'classifier_svm.cfr')
DISPLAY_FIXTURE: str = 'display.tif'
BINMASKS_FIXTURE: str = 'binmasks.tif'
MOVIE_FIXTURE: str = 'movie.avi'
PJSANNOTATIONS_FIXTURE: str = 'annotations.pjs'
MATANNOTATIONS_FIXTURE: str = 'annotations.mat'
SINGLE_CELL_PJSANNOTATIONS_FIXTURE: str = 'cell_00001.pjs'
XMLROIS_FIXTURE: str = 'rois.xml'
TMP_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/tmp/'
TMP_IMG_FILE: str = 'image.tif'
TMP_DISP_FILE: str = 'display.tif'
TMP_BINMASKS_FILE: str = 'binmasks.tif'
TMP_MOVIE_FILE: str = 'movie.avi'
TMP_PJS_FILE: str = 'annotations.pjs'
TMP_MAT_FILE: str = 'annotations.mat'
TMP_SINGLE_CELL_PJS_FILE: str = 'cell_00001.pjs'
TMP_XML_FILE: str = 'rois.xml'
PyJAMAS_FIXTURE: PyJAMAS = PyJAMAS()
PyJAMAS_FIXTURE.options.cbSetCWD(TMP_DIR)


@pytest.fixture
def image_fixture():
    return skimage.io.imread(os.path.join(FIXTURE_DIR, IMAGE_FIXTURE))


@pytest.fixture
def display_fixture():
    return skimage.io.imread(os.path.join(FIXTURE_DIR, DISPLAY_FIXTURE))


@pytest.fixture
def binmasks_fixture():
    return skimage.io.imread(os.path.join(FIXTURE_DIR, BINMASKS_FIXTURE))


@pytest.fixture
def pjsannotationspath_fixture():
    return os.path.join(FIXTURE_DIR, PJSANNOTATIONS_FIXTURE)


@pytest.fixture
def singlecellpjsannotationspath_fixture():
    return os.path.join(FIXTURE_DIR, SINGLE_CELL_PJSANNOTATIONS_FIXTURE)


@pytest.fixture
def matannotationspath_fixture():
    return os.path.join(FIXTURE_DIR, MATANNOTATIONS_FIXTURE)


@pytest.fixture
def imagepath_fixture():
    return os.path.join(FIXTURE_DIR, IMAGE_FIXTURE)


@pytest.fixture
def classifierpath_fixture():
    return (os.path.join(FIXTURE_DIR, classifier_fixture_filename) for classifier_fixture_filename in
            CLASSIFIER_FIXTURE)

@pytest.fixture
def xmlroispath_fixture():
    return os.path.join(FIXTURE_DIR, XMLROIS_FIXTURE)


@pytest.fixture
def movie_fixture():
    movie = cv2.VideoCapture(os.path.join(FIXTURE_DIR, MOVIE_FIXTURE))

    success, movie_array = movie.read()
    success, slice = movie.read()

    while success:
        movie_array = numpy.concatenate((movie_array, slice), axis=0)
        success, slice = movie.read()

    return movie_array


def test_cbLoadArray(image_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    assert numpy.array_equal(PyJAMAS_FIXTURE.slices, image_fixture)


def test_cbLoadTimeSeries(imagepath_fixture, image_fixture):
    PyJAMAS_FIXTURE.io.cbLoadTimeSeries(imagepath_fixture)
    assert numpy.array_equal(PyJAMAS_FIXTURE.slices, image_fixture)


def test_cbLoadClassifier(classifierpath_fixture):
    thepjscoefs: numpy.ndarray = None
    thetestcoefs: numpy.ndarray = None

    for aclassifier in classifierpath_fixture:
        PyJAMAS_FIXTURE.io.cbLoadClassifier(aclassifier)

        with gzip.open(aclassifier, "rb") as fh:
            theparameters = pickle.load(fh)
            theclassifier = theparameters.get('classifier')

            if type(theclassifier) is SVC:
                thepjscoefs = PyJAMAS_FIXTURE.batch_classifier.image_classifier.classifier.dual_coef_
                thetestcoefs = theclassifier.dual_coef_
            elif type(theclassifier) is LogisticRegression:
                thepjscoefs = PyJAMAS_FIXTURE.batch_classifier.image_classifier.classifier.coef_
                thetestcoefs = theclassifier.coef_

            assert numpy.array_equal(thepjscoefs, thetestcoefs)


def test_cbSaveClassifier(classifierpath_fixture):
    thepjscoefs: numpy.ndarray = None
    thetestcoefs: numpy.ndarray = None

    for aclassifier, afilename in zip(classifierpath_fixture, CLASSIFIER_FIXTURE):
        PyJAMAS_FIXTURE.io.cbLoadClassifier(aclassifier)
        theclassifier = PyJAMAS_FIXTURE.batch_classifier.image_classifier.classifier
        if type(theclassifier) is SVC:
            thepjscoefs = theclassifier.dual_coef_
        elif type(theclassifier) is LogisticRegression:
            thepjscoefs = theclassifier.coef_

        PyJAMAS_FIXTURE.io.cbSaveClassifier(os.path.join(TMP_DIR, afilename))
        PyJAMAS_FIXTURE.io.cbLoadClassifier(os.path.join(TMP_DIR, afilename))

        theclassifier = PyJAMAS_FIXTURE.batch_classifier.image_classifier.classifier
        if type(theclassifier) is SVC:
            thetestcoefs = theclassifier.dual_coef_
        elif type(theclassifier) is LogisticRegression:
            thetestcoefs = theclassifier.coef_

        assert numpy.array_equal(thepjscoefs, thetestcoefs)


def test_cbSaveTimeSeries(image_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbSaveTimeSeries(os.path.join(TMP_DIR, TMP_IMG_FILE))
    assert numpy.array_equal(image_fixture, skimage.io.imread(os.path.join(TMP_DIR, TMP_IMG_FILE)))


def test_cbSaveROI(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    roi_coords = RUtils.qpolygonf2ndarray(PyJAMAS_FIXTURE.polylines[0][0])
    x_range = (int(min(roi_coords[:, 0])), int(max(roi_coords[:, 0])))
    y_range = (int(min(roi_coords[:, 1])), int(max(roi_coords[:, 1])))
    z_range = (0, 0)

    PyJAMAS_FIXTURE.io.cbSaveROI(os.path.join(TMP_DIR, TMP_IMG_FILE), x_range, y_range, z_range)

    assert numpy.array_equal(
        image_fixture[z_range[0]:z_range[1] + 1, y_range[0]:y_range[1] + 1, x_range[0]:x_range[1] + 1],
        skimage.io.imread(os.path.join(TMP_DIR, TMP_IMG_FILE)))


def test_cbLoadAnnotations(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    with gzip.open(pjsannotationspath_fixture, "rb") as fh:
        fiducials = pickle.load(fh)
        polylines = pickle.load(fh)

    assert numpy.array_equal(fiducials, PyJAMAS_FIXTURE.fiducials) and \
           numpy.array_equal(
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in polylines]),
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in PyJAMAS_FIXTURE.polylines]))


def test_cbSaveAnnotations(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
    PyJAMAS_FIXTURE.io.cbSaveAnnotations(os.path.join(TMP_DIR, TMP_PJS_FILE))

    with gzip.open(os.path.join(TMP_DIR, TMP_PJS_FILE), "rb") as fh:
        fiducials = pickle.load(fh)
        polylines = pickle.load(fh)

    assert numpy.array_equal(fiducials, PyJAMAS_FIXTURE.fiducials) and \
           numpy.array_equal(
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in polylines]),
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in PyJAMAS_FIXTURE.polylines]))


def test_cbExportPolylineAnnotations(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
    PyJAMAS_FIXTURE.image.cbExpandSeeds(1, 1, sigma=2.0,
                                        wait_for_thread=True)  # you need to wait, otherwise the test fails!!!
    PyJAMAS_FIXTURE.removePolylineByIndex(0, 0)

    PyJAMAS_FIXTURE.options.cbSetCWD(TMP_DIR)

    # mimic click on first fiducial.
    x, y = PyJAMAS_FIXTURE.fiducials[0][0]
    PyJAMAS_FIXTURE.io.export_polyline_annotations(x, y)

    with gzip.open(os.path.join(TMP_DIR, TMP_SINGLE_CELL_PJS_FILE), "rb") as fexp, \
            gzip.open(os.path.join(TMP_DIR, TMP_SINGLE_CELL_PJS_FILE), "rb") as ffix:
        fiducials_exp = pickle.load(fexp)
        polylines_exp = pickle.load(fexp)

        fiducials_fix = pickle.load(ffix)
        polylines_fix = pickle.load(ffix)

        assert numpy.array_equal(fiducials_exp, fiducials_fix) and \
               numpy.array_equal(
                   numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in polylines_exp]),
                   numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in polylines_fix]))


def test_cbExportAllPolylineAnnotations(image_fixture, pjsannotationspath_fixture,
                                        singlecellpjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
    PyJAMAS_FIXTURE.image.cbExpandSeeds(1, 1, sigma=2.0,
                                        wait_for_thread=True)  # you need to wait, otherwise the test fails!!!
    PyJAMAS_FIXTURE.removePolylineByIndex(0, 0)
    PyJAMAS_FIXTURE.io.cbExportAllPolylineAnnotations(TMP_DIR)

    PyJAMAS_FIXTURE.io.cbLoadAnnotations([os.path.join(TMP_DIR, TMP_SINGLE_CELL_PJS_FILE)])

    with gzip.open(singlecellpjsannotationspath_fixture, "rb") as fh:
        fiducials = pickle.load(fh)
        polylines = pickle.load(fh)

    assert numpy.array_equal(fiducials, PyJAMAS_FIXTURE.fiducials) and \
           numpy.array_equal(
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in polylines]),
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in PyJAMAS_FIXTURE.polylines]))


def test_cbImportSIESTAAnnotations(matannotationspath_fixture, imagepath_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadTimeSeries(imagepath_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    fiducials = PyJAMAS_FIXTURE.fiducials.copy()
    polylines = PyJAMAS_FIXTURE.polylines.copy()

    PyJAMAS_FIXTURE.io.cbLoadTimeSeries(imagepath_fixture)
    PyJAMAS_FIXTURE.io.cbImportSIESTAAnnotations([matannotationspath_fixture])

    assert numpy.array_equal(fiducials, PyJAMAS_FIXTURE.fiducials) and \
           numpy.array_equal(polylines, PyJAMAS_FIXTURE.polylines)


def test_cbExportSIESTAAnnotations(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    fiducials = PyJAMAS_FIXTURE.fiducials.copy()
    polylines = PyJAMAS_FIXTURE.polylines.copy()

    PyJAMAS_FIXTURE.io.cbExportSIESTAAnnotations(os.path.join(TMP_DIR, TMP_PJS_FILE))
    PyJAMAS_FIXTURE.io.cbImportSIESTAAnnotations([os.path.join(TMP_DIR, TMP_PJS_FILE)])

    assert numpy.array_equal(fiducials, PyJAMAS_FIXTURE.fiducials) and \
           numpy.array_equal(
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in polylines]),
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in PyJAMAS_FIXTURE.polylines]))


def test_cbLoadAnnotations_additive(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    assert PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture], replace=False)


def test_cbImportSIESTAAnnotations_additive(image_fixture, matannotationspath_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture], replace=False)

    fiducials = PyJAMAS_FIXTURE.fiducials.copy()
    polylines = PyJAMAS_FIXTURE.polylines.copy()

    PyJAMAS_FIXTURE.io.cbImportSIESTAAnnotations([matannotationspath_fixture])
    PyJAMAS_FIXTURE.io.cbImportSIESTAAnnotations([matannotationspath_fixture], replace=False)

    assert numpy.array_equal(fiducials, PyJAMAS_FIXTURE.fiducials) and \
           numpy.array_equal(
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in polylines]),
               numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in PyJAMAS_FIXTURE.polylines]))


def test_cbSaveDisplay(display_fixture, image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
    PyJAMAS_FIXTURE.io.cbSaveDisplay(os.path.join(TMP_DIR, TMP_DISP_FILE))
    assert numpy.array_equal(display_fixture, skimage.io.imread(os.path.join(TMP_DIR, TMP_DISP_FILE)))


def test_cbExportMovie(movie_fixture, image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
    PyJAMAS_FIXTURE.io.cbExportMovie(os.path.join(TMP_DIR, TMP_MOVIE_FILE))

    movie = cv2.VideoCapture(os.path.join(FIXTURE_DIR, MOVIE_FIXTURE))

    success, movie_array = movie.read()
    success, slice = movie.read()

    while success:
        movie_array = numpy.concatenate((movie_array, slice), axis=0)
        success, slice = movie.read()

    assert numpy.array_equal(movie_fixture, movie_array)


def test_cbExportROIAndMasks(image_fixture, pjsannotationspath_fixture, binmasks_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
    PyJAMAS_FIXTURE.image.cbExpandSeeds(1, 1, sigma=2.0,
                                        wait_for_thread=True)  # you need to wait, otherwise the test fails!!!
    PyJAMAS_FIXTURE.removePolylineByIndex(0, 0)

    PyJAMAS_FIXTURE.options.cbSetCWD(TMP_DIR)

    PyJAMAS_FIXTURE.io.cbExportROIAndMasks(
        numpy.array([[0, 0], [PyJAMAS_FIXTURE.width - 1, PyJAMAS_FIXTURE.height - 1]]))

    filenameext = os.path.join(
        PyJAMAS_FIXTURE.io.generate_ROI_filename((0, PyJAMAS_FIXTURE.width - 1), (0, PyJAMAS_FIXTURE.height - 1),
                                                 (PyJAMAS_FIXTURE.curslice, PyJAMAS_FIXTURE.curslice),
                                                 PyJAMAS.image_extensions[0], relative=True))
    filename, _ = os.path.splitext(filenameext)
    path_to_image: str = os.path.join(TMP_DIR, filename, "image", filenameext)
    path_to_mask: str = os.path.join(TMP_DIR, filename, "mask", filenameext)

    assert numpy.array_equal(image_fixture[PyJAMAS_FIXTURE.curslice:PyJAMAS_FIXTURE.curslice + 1],
                             skimage.io.imread(path_to_image)) and \
           numpy.array_equal(binmasks_fixture, skimage.io.imread(path_to_mask))


def test_cbExportAnnotationsXML(image_fixture, pjsannotationspath_fixture, xmlroispath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
    PyJAMAS_FIXTURE.io.cbExportAnnotationsXML(os.path.join(TMP_DIR, TMP_XML_FILE))

    xmlreader_pjs = PascalVocReader(os.path.join(TMP_DIR, TMP_XML_FILE))
    xmlreader_fixture = PascalVocReader(xmlroispath_fixture)

    assert xmlreader_pjs.getShapes() == xmlreader_fixture.getShapes()


def test_cbExportCurrentAnnotationsBinaryImage(binmasks_fixture, image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    PyJAMAS_FIXTURE.image.cbExpandSeeds(1, 1, sigma=2.0,
                                        wait_for_thread=True)  # you need to wait, otherwise the test fails!!!
    PyJAMAS_FIXTURE.removePolylineByIndex(0, 0)

    PyJAMAS_FIXTURE.io.cbExportCurrentAnnotationsBinaryImage(os.path.join(TMP_DIR, TMP_BINMASKS_FILE),
                                                             numpy.array([[0, 0], [PyJAMAS_FIXTURE.width - 1,
                                                                                   PyJAMAS_FIXTURE.height - 1]]))

    assert numpy.array_equal(binmasks_fixture, skimage.io.imread(os.path.join(TMP_DIR, TMP_BINMASKS_FILE)))


PyJAMAS_FIXTURE.app.quit()
