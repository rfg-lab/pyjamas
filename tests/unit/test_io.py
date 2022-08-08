import os.path

import numpy
import pytest

from pyjamas.pjscore import PyJAMAS

TMP_DIR: str = '/Users/rodrigo/src/pyjamas_dev/tests/tmp/'
TMP_IMG_FILE: str = 'animage.tif'


@pytest.fixture
def pjs_fixture():
    return PyJAMAS()


@pytest.fixture
def im3Dfw_fixture():
    return PyJAMAS().slices


@pytest.fixture
def im3Dbw_fixture():
    return PyJAMAS().slices[:, :, -1::-1]


def test_cbLoadArray(pjs_fixture, im3Dbw_fixture):
    pjs_fixture.io.cbLoadArray(im3Dbw_fixture)
    assert numpy.array_equal(pjs_fixture.slices, im3Dbw_fixture)


def test_cbSaveTimeSeries(pjs_fixture, im3Dfw_fixture):
    assert pjs_fixture.io.cbSaveTimeSeries(os.path.join(TMP_DIR, TMP_IMG_FILE))


def test_cbLoadTimeSeries(pjs_fixture, im3Dfw_fixture):
    assert numpy.array_equal(pjs_fixture.io.cbLoadTimeSeries(os.path.join(TMP_DIR, TMP_IMG_FILE)), im3Dfw_fixture)
