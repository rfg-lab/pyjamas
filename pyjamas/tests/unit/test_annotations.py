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

import numpy
import PyQt6.QtCore as QtCore
import PyQt6.QtGui as QtGui

gc.disable()

import os

import pytest

from pyjamas.pjscore import PyJAMAS
from pyjamas.rutils import RUtils
import pyjamas.tests.unit.pjsfixtures as pjsfixtures

pytest_plugins = ('pytest-qt',)

PyJAMAS_FIXTURE: PyJAMAS = PyJAMAS()
os.makedirs(pjsfixtures.TMP_DIR, exist_ok=True)
PyJAMAS_FIXTURE.options.cbSetCWD(pjsfixtures.TMP_DIR)


@pytest.mark.usefixtures("image_fixture")
@pytest.mark.usefixtures("pjsannotationspath_fixture")
def test_cbDeleteAllFiducials(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)  # loads a sample image
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])  # loads sample annotations

    assert len(PyJAMAS_FIXTURE.fiducials[
                   0]) > 0  # checking that fiducials are present in the first time point after loading annotation fixture
    assert len(PyJAMAS_FIXTURE.polylines[0]) > 0  # checking that polylines are present in the first time point
    assert PyJAMAS_FIXTURE.annotations.cbDeleteAllFiducials()  # checking that the function runs and returns True (success!!)
    assert len(PyJAMAS_FIXTURE.fiducials[0]) == 0  # checking that fiducials have been deleted in the first time point
    assert len(PyJAMAS_FIXTURE.fiducials[-1]) == 0  # and in the last
    assert len(PyJAMAS_FIXTURE.polylines[0]) > 0  # but polylines are still there


@pytest.mark.parametrize(["arow", "acol"], pjsfixtures.A_FEW_ROW_COL_COORDINATES)
def test_cbNoAnn(qtbot, arow, acol):
    PyJAMAS_FIXTURE.gView.viewport().setMouseTracking(True)
    PyJAMAS_FIXTURE.gView.viewport().setAttribute(QtCore.Qt.WidgetAttribute.WA_Hover)
    assert PyJAMAS_FIXTURE.annotations.cbNoAnn()
    assert PyJAMAS_FIXTURE.annotation_mode == PyJAMAS.no_annotations

    viewport = PyJAMAS_FIXTURE.gView.viewport()

    row = arow
    col = acol

    pos = QtCore.QPointF(col, row+16)  # this magic number here is to account for spacing introduced somewhere (menu bar)?

    # Create a HoverMove event instead
    mouse_event = QtGui.QMouseEvent(
        QtCore.QEvent.Type.MouseMove,
        pos,  # new position
        QtCore.Qt.MouseButton.NoButton,
        QtCore.Qt.MouseButton.NoButton,
        QtCore.Qt.KeyboardModifier.NoModifier
    )
    QtCore.QCoreApplication.postEvent(viewport, mouse_event)

    qtbot.wait(100)
    QtCore.QCoreApplication.processEvents()

    statusbar_text = PyJAMAS_FIXTURE.statusbar.currentMessage()

    assert int(statusbar_text[statusbar_text.find(":")+1:]) == PyJAMAS_FIXTURE.imagedata[row, col]

@pytest.mark.usefixtures("image_fixture")
@pytest.mark.usefixtures("pjsannotationspath_fixture")
def test_cbHideAnn(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)  # loads a sample image
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])  # loads sample annotations

    # assert annotations visible
    assert PyJAMAS_FIXTURE.show_annotations
    assert len(PyJAMAS_FIXTURE.gScene.items()) > 0

    # assert annotations invisible
    assert PyJAMAS_FIXTURE.annotations.cbHideAnn()
    assert not PyJAMAS_FIXTURE.show_annotations

    print(f"the remaining item is {PyJAMAS_FIXTURE.gScene.items()[0]}")

    assert len(PyJAMAS_FIXTURE.gScene.items()) == 1  # the actual image is an QGraphicsItem

    PyJAMAS_FIXTURE.annotations.cbHideAnn()


@pytest.mark.parametrize(["arow", "acol"], pjsfixtures.A_FEW_ROW_COL_COORDINATES)
def test_cbFiducials(qtbot, arow, acol):
    assert PyJAMAS_FIXTURE.annotations.cbFiducials()
    assert PyJAMAS_FIXTURE.annotation_mode == PyJAMAS.fiducial_annotations

    len_fiducials = len(PyJAMAS_FIXTURE.fiducials[0])
    len_graphicitems = len(PyJAMAS_FIXTURE.gScene.items())

    viewport = PyJAMAS_FIXTURE.gView.viewport()

    row = arow
    col = acol

    pos = QtCore.QPointF(col, row+16)  # this magic number here is to account for spacing introduced somewhere (menu bar)?

    mouse_event = QtGui.QMouseEvent(
        QtCore.QEvent.Type.MouseButtonPress,
        pos,  # new position
        QtCore.Qt.MouseButton.NoButton,  # not checked in pjseventfilter.
        QtCore.Qt.MouseButton.LeftButton,  # checked in pjseventfilter.
        QtCore.Qt.KeyboardModifier.NoModifier
    )
    QtCore.QCoreApplication.postEvent(viewport, mouse_event)

    QtCore.QCoreApplication.processEvents()
    qtbot.wait(100)

    assert len(PyJAMAS_FIXTURE.fiducials[0]) == len_fiducials+1
    assert len(PyJAMAS_FIXTURE.gScene.items()) == len_graphicitems+1

    mouse_event = QtGui.QMouseEvent(
        QtCore.QEvent.Type.MouseMove,
        pos,  # new position
        QtCore.Qt.MouseButton.NoButton,  # not checked in pjseventfilter.
        QtCore.Qt.MouseButton.NoButton,  # checked in pjseventfilter.
        QtCore.Qt.KeyboardModifier.NoModifier
    )
    QtCore.QCoreApplication.postEvent(viewport, mouse_event)

    QtCore.QCoreApplication.processEvents()
    qtbot.wait(100)

    mouse_event = QtGui.QMouseEvent(
        QtCore.QEvent.Type.MouseButtonPress,
        pos,  # new position
        QtCore.Qt.MouseButton.NoButton,  # not checked in pjseventfilter.
        QtCore.Qt.MouseButton.RightButton,  # checked in pjseventfilter.
        QtCore.Qt.KeyboardModifier.NoModifier
    )
    QtCore.QCoreApplication.postEvent(viewport, mouse_event)

    QtCore.QCoreApplication.processEvents()
    qtbot.wait(100)

    assert len(PyJAMAS_FIXTURE.fiducials[0]) == len_fiducials
    assert len(PyJAMAS_FIXTURE.gScene.items()) == len_graphicitems

def test_cbRectangles():
    assert PyJAMAS_FIXTURE.annotations.cbRectangles()
    assert PyJAMAS_FIXTURE.annotation_mode == PyJAMAS.rectangle_annotations


def test_cbPolylines():
    assert PyJAMAS_FIXTURE.annotations.cbPolylines()
    assert PyJAMAS_FIXTURE.annotation_mode == PyJAMAS.polyline_annotations


def test_cbLiveWire():
    assert PyJAMAS_FIXTURE.annotations.cbLiveWire()
    assert PyJAMAS_FIXTURE.annotation_mode == PyJAMAS.livewire_annotations


def test_cbInflateBalloon():
    assert PyJAMAS_FIXTURE.annotations.cbInflateBalloon()
    assert PyJAMAS_FIXTURE.annotation_mode == PyJAMAS.inflate_balloon


def test_cbCopyPolyline():
    assert PyJAMAS_FIXTURE.annotations.cbCopyPolyline()
    assert PyJAMAS_FIXTURE.annotation_mode == PyJAMAS.copy_polyline


@pytest.mark.usefixtures("image_fixture")
@pytest.mark.usefixtures("pjsannotationspath_fixture")
def test_cbPastePolyline(image_fixture, pjsannotationspath_fixture):
    PyJAMAS_FIXTURE.io.cbLoadArray(image_fixture)  # loads a sample image
    PyJAMAS_FIXTURE.io.cbLoadAnnotations([pjsannotationspath_fixture])  # loads sample annotations

    PyJAMAS_FIXTURE._copied_poly_ = PyJAMAS_FIXTURE.polylines[0][0]
    assert PyJAMAS_FIXTURE.annotations.cbPastePolyline(False)
    assert PyJAMAS_FIXTURE.polylines[0][0] == PyJAMAS_FIXTURE.polylines[0][-1]

    PyJAMAS_FIXTURE._copied_poly_ = PyJAMAS_FIXTURE.polylines[0][0]
    assert PyJAMAS_FIXTURE.annotations.cbPastePolyline(True)
    assert numpy.all((RUtils.qpolygonf2ndarray(PyJAMAS_FIXTURE.polylines[0][0]) + PyJAMAS_FIXTURE.annotations.PIX_SHIFT) ==
                     RUtils.qpolygonf2ndarray(PyJAMAS_FIXTURE.polylines[0][-1]))

@pytest.mark.usefixtures("image_fixture")
@pytest.mark.usefixtures("pjsannotationspath_fixture")
def test_cbMovePolyline(image_fixture, pjsannotationspath_fixture):
    assert PyJAMAS_FIXTURE.annotations.cbMovePolyline()
    assert PyJAMAS_FIXTURE.annotation_mode == PyJAMAS.move_polyline
