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
# coverage run -m pytest
# or if you want to include branches:
# coverage run --branch -m pytest
# followed by:
# coverage report -i

import os

import  numpy
import pytest

from pyjamas.pjscore import PyJAMAS
from pyjamas.rimage.rimutils import rimutils
from pyjamas.rutils import RUtils
from pyjamas.rcallbacks.rcbimage import projection_types
import pyjamas.tests.unit.pjsfixtures as pjsfixtures

PyJAMAS_FIXTURE: PyJAMAS = PyJAMAS()
PyJAMAS_FIXTURE.options.cbSetCWD(pjsfixtures.TMP_DIR)


@pytest.mark.usefixtures("projcatfolder_fixture")
def test_cbBatchProjectConcat(projcatfolder_fixture):
    output_file: str = os.path.join(pjsfixtures.TMP_DIR, pjsfixtures.TMP_PROJCAT_FILE)

    for aprojectiontype in projection_types:
        if aprojectiontype == projection_types.MAX:
            proj_fn = rimutils.mip
        elif aprojectiontype == projection_types.SUM:
            proj_fn = rimutils.sip

        PyJAMAS_FIXTURE.batch.cbBatchProjectConcat(projcatfolder_fixture, None, output_file, aprojectiontype, wait_for_thread=True)

        projected_array: numpy.ndarray = None

        for afile in RUtils.extract_file_paths(projcatfolder_fixture, ['.tif']):
            _, fname = os.path.split(afile)
            im3D = numpy.expand_dims(proj_fn(rimutils.read_stack(afile)), axis=0)

            if projected_array is not None:
                projected_array = numpy.concatenate((projected_array, im3D), axis=0)

            else:
                projected_array = im3D.copy()

        assert numpy.array_equal(rimutils.read_stack(output_file), projected_array)


PyJAMAS_FIXTURE.app.quit()
