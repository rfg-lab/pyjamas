import os.path

import numpy
import pytest
import skimage

from pyjamas.pjscore import PyJAMAS

FIXTURE_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/unit/fixtures/'
IMAGE_FIXTURE: str = 'image.tif'
PJSANNOTATIONS_FIXTURE: str = 'annotations.pjs'
TMP_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/tmp/'
TMP_IMG_FILE: str = 'image.tif'
TMP_PJS_FILE: str = 'annotations.pjs'
TMP_MAT_FILE: str = 'annotations.mat'


@pytest.fixture
def pjs_fixture():
    return PyJAMAS()


@pytest.fixture
def image_fixture():
    return skimage.io.imread(os.path.join((FIXTURE_DIR, IMAGE_FIXTURE)))


@pytest.fixture
def pjsannotationspath_fixture():
    return os.path.join(FIXTURE_DIR, PJSANNOTATIONS_FIXTURE)


@pytest.fixture
def imagepath_fixture():
    return os.path.join(FIXTURE_DIR, IMAGE_FIXTURE)


def test_cbLoadArray(pjs_fixture, image_fixture):
    assert pjs_fixture.io.cbLoadArray(image_fixture)


def test_cbSaveTimeSeries(pjs_fixture):
    assert pjs_fixture.io.cbSaveTimeSeries(os.path.join(TMP_DIR, TMP_IMG_FILE))


def test_cbLoadTimeSeries(pjs_fixture, imagepath_fixture):
    assert pjs_fixture.io.cbLoadTimeSeries(imagepath_fixture)


def test_cbLoadAnnotations(pjs_fixture, pjsannotationspath_fixture):
    assert pjs_fixture.io.cbLoadAnnotations(pjsannotationspath_fixture)


def test_cbSaveAnnotations(pjs_fixture):
    assert pjs_fixture.io.cbSaveAnnotations(os.path.join(TMP_DIR, TMP_PJS_FILE))


def test_cbLoadAnnotations_additive(pjs_fixture, pjsannotationspath_fixture):
    assert pjs_fixture.io.cbLoadAnnotations(pjsannotationspath_fixture, replace=False)


def test_cbImportSIESTAAnnotations(pjs_fixture):
    assert pjs_fixture.io.cbImportSIESTAAnnotations(os.path.join(FIXTURE_DIR, PJSANNOTATIONS_FIXTURE))


def test_cbExportSIESTAAnnotations(pjs_fixture):
    assert pjs_fixture.io.cbExportSIESTAAnnotations(os.path.join(TMP_DIR, TMP_MAT_FILE))


def test_cbImportSIESTAAnnotations_additive(pjs_fixture):
    assert pjs_fixture.io.cbImportSIESTAAnnotations(os.path.join(FIXTURE_DIR, PJSANNOTATIONS_FIXTURE), replace=False)
