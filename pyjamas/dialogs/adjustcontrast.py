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

import numpy
from PyQt5 import QtCore, QtWidgets

from pyjamas.dialogs.matplotlibdialog import MatplotlibDialog
from pyjamas.external.qrangeslider import QRangeSlider
from pyjamas.pjscore import PyJAMAS


class AdjustContrastDialog(object):
    min_pix_percentile: int = 0
    max_pix_percentile: int = 100

    def __init__(self, pjs: PyJAMAS):
        super().__init__()

        self.pjs = pjs
        self.image: numpy.ndarray = self.pjs.slices[self.pjs.curslice]
        self.preview_window: MatplotlibDialog = None

        self.prev_min_pix_percentile: int = self.pjs.min_pix_percentile
        self.prev_max_pix_percentile: int = self.pjs.max_pix_percentile

    def setupUi(self, Dialog, min_percentile=None, max_percentile=None):

        if min_percentile is None or min_percentile is False:
            min_percentile = AdjustContrastDialog.min_pix_percentile

        if max_percentile is None or max_percentile is False:
            max_percentile = AdjustContrastDialog.max_pix_percentile

        self.dialog = Dialog
        self.dialog.setObjectName("Dialog")
        self.dialog.resize(221, 245)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Ignored, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.dialog.sizePolicy().hasHeightForWidth())
        self.dialog.setSizePolicy(sizePolicy)
        self.buttonBox = QtWidgets.QDialogButtonBox(self.dialog)
        self.buttonBox.setGeometry(QtCore.QRect(-150, 200, 341, 32))
        self.buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.buttonBox.setObjectName("buttonBox")
        self.groupBox_3 = QtWidgets.QGroupBox(self.dialog)
        self.groupBox_3.setGeometry(QtCore.QRect(20, 110, 181, 81))
        self.groupBox_3.setObjectName("groupBox_3")
        self.sbmin = QtWidgets.QSpinBox(self.groupBox_3)
        self.sbmin.setGeometry(QtCore.QRect(5, 50, 48, 24))
        self.sbmin.setObjectName("sbmin")
        self.sbmin.setMinimum(0)
        self.sbmin.setValue(min_percentile)
        self.sbmax = QtWidgets.QSpinBox(self.groupBox_3)
        self.sbmax.setGeometry(QtCore.QRect(130, 50, 48, 24))
        self.sbmax.setObjectName("sbmax")
        self.sbmax.setMaximum(100)
        self.sbmax.setValue(max_percentile)
        self.pushButton = QtWidgets.QPushButton(self.groupBox_3)
        self.pushButton.setGeometry(QtCore.QRect(55, 47, 71, 32))
        self.pushButton.setObjectName("pushButton")
        self.horizontalSlider = QRangeSlider(self.groupBox_3)
        self.horizontalSlider.setGeometry(QtCore.QRect(4, 20, 171, 22))
        self.horizontalSlider.setObjectName("horizontalSlider")
        self.horizontalSlider.setRange(min_percentile, max_percentile)

        self.retranslateUi()
        self.pushButton.pressed.connect(self._auto_adjust)
        self.buttonBox.rejected.connect(self.reject)
        self.buttonBox.accepted.connect(self.accept)
        self.sbmin.valueChanged.connect(self._update_minmax_sb)
        self.sbmax.valueChanged.connect(self._update_minmax_sb)
        self.horizontalSlider.endValueChanged.connect(self._update_minmax_slider)
        self.horizontalSlider.startValueChanged.connect(self._update_minmax_slider)
        #self.horizontalSlider.minValueChanged.connect(self._update_minmax_slider)
        #self.horizontalSlider.maxValueChanged.connect(self._update_minmax_slider)
        QtCore.QMetaObject.connectSlotsByName(self.dialog)

    def accept(self):
        #self.close_preview_window()
        AdjustContrastDialog.min_pix_percentile = self.sbmin.value()
        AdjustContrastDialog.max_pix_percentile = self.sbmax.value()

        self.dialog.accept()

    def reject(self):
        #self.close_preview_window()
        self.pjs.min_pix_percentile = self.prev_min_pix_percentile
        self.pjs.max_pix_percentile = self.prev_max_pix_percentile

        self.pjs.displayData()

        self.dialog.reject()

    def retranslateUi(self):
        _translate = QtCore.QCoreApplication.translate
        self.dialog.setWindowTitle(_translate("Dialog", "Adjust contrast"))
        self.groupBox_3.setTitle(_translate("Dialog", "Min and max percentile"))
        self.pushButton.setText(_translate("Dialog", "Auto"))

    def _update_minmax_sb(self) -> bool:
        #self.label_numobj.setText(str(self.max_num_objects_dial.value()))
        #self.horizontalSlider.setStart(self.sbmin.value())
        #self.horizontalSlider.setEnd(self.sbmax.value())

        self.horizontalSlider.endValueChanged.disconnect()
        self.horizontalSlider.startValueChanged.disconnect()
        self.horizontalSlider.setRange(self.sbmin.value(), self.sbmax.value())
        self.horizontalSlider.endValueChanged.connect(self._update_minmax_slider)
        self.horizontalSlider.startValueChanged.connect(self._update_minmax_slider)

        self.update_curslice()
        self.dialog.raise_()
        self.dialog.activateWindow()

        return True

    def _update_minmax_slider(self) -> bool:
        self.sbmin.valueChanged.disconnect()
        self.sbmax.valueChanged.disconnect()
        self.sbmin.setValue(self.horizontalSlider.start())
        self.sbmax.setValue(self.horizontalSlider.end())
        self.sbmin.valueChanged.connect(self._update_minmax_sb)
        self.sbmax.valueChanged.connect(self._update_minmax_sb)

        self.update_curslice()
        self.dialog.raise_()
        self.dialog.activateWindow()
        return True

    def _auto_adjust(self) -> bool:
        self.sbmin.setValue(50)
        self.sbmax.setValue(100)

        return True

    def parameters(self) -> dict:
        #AdjustContrastDialog.min_pix_percentile = self.sbmin.value()
        #AdjustContrastDialog.max_pix_percentile = self.sbmax.value()

        theparameters = {'min_percentile': self.sbmin.value(),
                         'max_percentile': self.sbmax.value()}

        return theparameters

    def update_curslice(self) -> bool:
        parameters = self.parameters()

        self.pjs.min_pix_percentile = parameters.get('min_percentile', 0)
        self.pjs.max_pix_percentile = parameters.get('max_percentile', 100)

        self.pjs.displayData()

        return True
