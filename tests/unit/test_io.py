import gzip
import os.path
import pickle

import cv2
import numpy
import pytest
import skimage
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from tensorflow.keras.models import Model

from pyjamas.pjscore import PyJAMAS
from pyjamas.rimage.rimml.batchclassifier import BatchClassifier
from pyjamas.rimage.rimml.batchneuralnet import BatchNeuralNet
from pyjamas.rimage.rimml.rimlr import lr
from pyjamas.rimage.rimml.rimsvm import svm
from pyjamas.rimage.rimml.rimunet import UNet
from pyjamas.rutils import RUtils

FIXTURE_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/unit/fixtures/'
IMAGE_FIXTURE: str = 'image.tif'
CLASSIFIER_LR_FIXTURE: str = 'classifier_lr.cfr'
CLASSIFIER_SVM_FIXTURE: str = 'classifier_svm.cfr'
DISPLAY_FIXTURE: str = 'display.tif'
BINMASKS_FIXTURE: str = 'binmasks.tif'
MOVIE_FIXTURE: str = 'movie.avi'
PJSANNOTATIONS_FIXTURE: str = 'annotations.pjs'
MATANNOTATIONS_FIXTURE: str = 'annotations.mat'
TMP_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/tmp/'
TMP_IMG_FILE: str = 'image.tif'
TMP_DISP_FILE: str = 'display.tif'
TMP_BINMASKS_FILE: str = 'binmasks.tif'
TMP_MOVIE_FILE: str = 'movie.avi'
TMP_PJS_FILE: str = 'annotations.pjs'
TMP_MAT_FILE: str = 'annotations.mat'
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
def matannotationspath_fixture():
    return os.path.join(FIXTURE_DIR, MATANNOTATIONS_FIXTURE)


@pytest.fixture
def imagepath_fixture():
    return os.path.join(FIXTURE_DIR, IMAGE_FIXTURE)


@pytest.fixture
def classifierpath_fixture():
    return os.path.join(FIXTURE_DIR, CLASSIFIER_LR_FIXTURE), os.path.join(FIXTURE_DIR, CLASSIFIER_SVM_FIXTURE)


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


# todo:
def test_cbSaveClassifier():
    pass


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


# todo:
def test_cbExportPolylineAnnotations():
    pass


# todo:
def test_cbExportAllPolylineAnnotations():
    pass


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


#  todo:
def test_cbExportROIAndMasks(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    assert PyJAMAS_FIXTURE.io.cbExportROIAndMasks(RUtils.qpolygonf2ndarray(PyJAMAS_FIXTURE.polylines[0][0]))


# todo:
def test_cbExportAnnotationsXML(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    assert PyJAMAS_FIXTURE.io.cbExportAnnotationsXML(os.path.join(TMP_DIR, TMP_DISP_FILE))


def test_cbExportCurrentAnnotationsBinaryImage(binmasks_fixture, image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])

    PyJAMAS_FIXTURE.image.cbExpandSeeds(1, 1, sigma=2.0,
                                        wait_for_thread=True)  # you need to wait, otherwise the test fails!!!
    PyJAMAS_FIXTURE.removePolylineByIndex(0, 0)

    PyJAMAS_FIXTURE.io.cbExportCurrentAnnotationsBinaryImage(os.path.join(TMP_DIR, TMP_BINMASKS_FILE))

    assert numpy.array_equal(binmasks_fixture, skimage.io.imread(os.path.join(TMP_DIR, TMP_BINMASKS_FILE)))


PyJAMAS_FIXTURE.app.quit()
