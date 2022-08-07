import numpy
import pytest

from pyjamas.pjscore import PyJAMAS


@pytest.fixture
def pjs_fixture():
    return PyJAMAS()


@pytest.fixture
def im3bw_fixture():
    return PyJAMAS().slices[:, :, -1::-1]


def test_cbLoadArray(pjs_fixture, im3Dbw_fixture):
    pjs_fixture.io.cbLoadArray(im3Dbw_fixture)
    assert numpy.array_equal(pjs_fixture.slices, im3Dbw_fixture)
