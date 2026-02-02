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

# tests for core code not accessible through callbacks
# for coverage, run:
# coverage run -m pytest -s
# or if you want to include branches:
# coverage run --branch -m pytest
# followed by:
# coverage report -i

import gzip
import os
import pickle

import numpy
import pytest

import pyjamas.tests.unit.pjsfixtures as pjsfixtures
from pyjamas.rutils import RUtils
from pyjamas.pjscore import PyJAMAS


PyJAMAS_FIXTURE: PyJAMAS = PyJAMAS()
os.makedirs(pjsfixtures.TMP_DIR, exist_ok=True)
PyJAMAS_FIXTURE.options.cbSetCWD(pjsfixtures.TMP_DIR)

@pytest.mark.usefixtures("image_fixture")
@pytest.mark.usefixtures("pjsannotationspath_fixture")
def test_contextmanager(image_fixture, pjsannotationspath_fixture):
    with PyJAMAS_FIXTURE:
        PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)
        PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])
        PyJAMAS_FIXTURE.image.cbGoTo(2)

        with gzip.open(pjsannotationspath_fixture, "rb") as fh:
            fiducials = pickle.load(fh)
            polylines = pickle.load(fh)

        assert numpy.array_equal(fiducials, PyJAMAS_FIXTURE.fiducials) and \
               numpy.array_equal(
                   numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in polylines]),
                   numpy.asarray([RUtils.qpolygonf2list(apolyline) for apolyline in PyJAMAS_FIXTURE.polylines]))

        assert PyJAMAS_FIXTURE.curslice == 2

    assert PyJAMAS_FIXTURE.curslice == 0
    assert PyJAMAS_FIXTURE.fiducials[PyJAMAS_FIXTURE.curslice] == []
    assert PyJAMAS_FIXTURE.polylines[PyJAMAS_FIXTURE.curslice] == []

