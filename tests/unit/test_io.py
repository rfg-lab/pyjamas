import os.path

import numpy
import pytest
import skimage

from pyjamas.pjscore import PyJAMAS

FIXTURE_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/unit/fixtures/'
IMAGE_FIXTURE: str = 'image.tif'
DISPLAY_FIXTURE: str = 'display.tif'
PJSANNOTATIONS_FIXTURE: str = 'annotations.pjs'
MATANNOTATIONS_FIXTURE: str = 'annotations.mat'
TMP_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/tmp/'
TMP_IMG_FILE: str = 'image.tif'
TMP_DISP_FILE: str = 'display.tif'
TMP_MOVIE_FILE: str = 'movie.avi'
TMP_PJS_FILE: str = 'annotations.pjs'
TMP_MAT_FILE: str = 'annotations.mat'
PyJAMAS_FIXTURE: PyJAMAS = PyJAMAS()


@pytest.fixture
def image_fixture():
    return skimage.io.imread(os.path.join(FIXTURE_DIR, IMAGE_FIXTURE))


@pytest.fixture
def display_fixture():
    return skimage.io.imread(os.path.join(FIXTURE_DIR, DISPLAY_FIXTURE))


@pytest.fixture
def pjsannotationspath_fixture():
    return os.path.join(FIXTURE_DIR, PJSANNOTATIONS_FIXTURE)


@pytest.fixture
def matannotationspath_fixture():
    return os.path.join(FIXTURE_DIR, MATANNOTATIONS_FIXTURE)


@pytest.fixture
def imagepath_fixture():
    return os.path.join(FIXTURE_DIR, IMAGE_FIXTURE)


def test_cbLoadArray(image_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
    assert numpy.array_equal(PyJAMAS_FIXTURE.slices, image_fixture)


def test_cbSaveTimeSeries():
    assert PyJAMAS_FIXTURE.io.cbSaveTimeSeries(os.path.join(TMP_DIR, TMP_IMG_FILE))


def test_cbLoadTimeSeries(imagepath_fixture, image_fixture):
    PyJAMAS_FIXTURE.io.cbLoadTimeSeries(imagepath_fixture)
    assert numpy.array_equal(PyJAMAS_FIXTURE.slices, image_fixture)


def test_cbLoadAnnotations(pjsannotationspath_fixture):
    assert PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])


def test_cbSaveAnnotations():
    assert PyJAMAS_FIXTURE.io.cbSaveAnnotations(os.path.join(TMP_DIR, TMP_PJS_FILE))


def test_cbLoadAnnotations_additive(pjsannotationspath_fixture):
    assert PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture], replace=False)


def test_cbImportSIESTAAnnotations(matannotationspath_fixture):
    assert PyJAMAS_FIXTURE.io.cbImportSIESTAAnnotations([matannotationspath_fixture])


def test_cbExportSIESTAAnnotations():
    assert PyJAMAS_FIXTURE.io.cbExportSIESTAAnnotations(os.path.join(TMP_DIR, TMP_MAT_FILE))


def test_cbImportSIESTAAnnotations_additive(matannotationspath_fixture):
    assert PyJAMAS_FIXTURE.io.cbImportSIESTAAnnotations([matannotationspath_fixture],
                                                        replace=False)


def test_cbSaveDisplay(display_fixture, imagepath_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadTimeSeries(imagepath_fixture)
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture], replace=False)
    PyJAMAS_FIXTURE.io.cbSaveDisplay(os.path.join(TMP_DIR, TMP_DISP_FILE))
    assert numpy.array_equal(display_fixture, skimage.io.imread(os.path.join(TMP_DIR, TMP_DISP_FILE)))


def test_cbExportMovie():
    assert PyJAMAS_FIXTURE.io.cbExportMovie(os.path.join(TMP_DIR, TMP_MOVIE_FILE))


PyJAMAS_FIXTURE.app.quit()
