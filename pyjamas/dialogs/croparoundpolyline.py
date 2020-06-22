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

from PyQt5 import QtCore, QtWidgets
from pyjamas.pjscore import PyJAMAS


class CropAroundDialog:
    margin_size: int = 0
    persist_flag: bool = False
    save_flag: bool = False

    def __init__(self, pjs: PyJAMAS):
        super().__init__()
        self.pjs = pjs

    def setupUi(self, Dialog, parameters: dict = None):
        if parameters is None or parameters is False:
            parameters = {
                'persist_flag': CropAroundDialog.persist_flag,
                'margin_size': CropAroundDialog.margin_size,
                'save_flag': CropAroundDialog.save_flag}

        CropAroundDialog.persist_flag = parameters.get('persist_flag', CropAroundDialog.persist_flag)
        CropAroundDialog.margin_size = parameters.get('margin_size', CropAroundDialog.margin_size)
        CropAroundDialog.save_flag = parameters.get('save_flag', CropAroundDialog.save_flag)

        _translate = QtCore.QCoreApplication.translate
        self.dialog = Dialog
        Dialog.setObjectName("Dialog")
        Dialog.resize(250, 250)
        self.buttonBox = QtWidgets.QDialogButtonBox(self.dialog)
        self.buttonBox.setGeometry(QtCore.QRect(-125, 200, 341, 32))
        self.buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel | QtWidgets.QDialogButtonBox.Ok)
        self.buttonBox.setObjectName("buttonBox")
        self.checkbox = QtWidgets.QCheckBox(Dialog)
        self.checkbox.setGeometry(QtCore.QRect(20, 30, 161, 20))
        self.checkbox.setObjectName('checkBox')
        self.checkbox.setChecked(CropAroundDialog.persist_flag)
        self.checkbox_2 = QtWidgets.QCheckBox(Dialog)
        self.checkbox_2.setGeometry(QtCore.QRect(20, 80, 161, 20))
        self.checkbox_2.setObjectName('checkBox_2')
        self.checkbox_2.setChecked(CropAroundDialog.save_flag)
        self.spinbox = QtWidgets.QSpinBox(Dialog)
        self.spinbox.setGeometry(QtCore.QRect(20, 130, 50, 24))
        self.spinbox.setMinimum(0)
        self.spinbox.setMaximum(min(self.pjs.height, self.pjs.width))
        self.spinbox.setValue(CropAroundDialog.margin_size)
        self.spinbox.setObjectName('spinBox')
        self.sblabel = QtWidgets.QLabel(Dialog)
        self.sblabel.setGeometry(QtCore.QRect(75, 130, 161, 24))

        self.retranslateUi(Dialog)

        self.sblabel.raise_()

        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Specify Crop Preferences"))
        self.checkbox.setText(_translate("Dialog", "Consider only this slice"))
        self.checkbox_2.setText(_translate("Dialog", "Save cropping rectangle"))
        self.sblabel.setText(_translate("Dialog", "Margin Size (pixels)"))

    def parameters(self) -> dict:

        CropAroundDialog.persist_flag = self.checkbox.checkState()
        CropAroundDialog.margin_size = int(self.spinbox.value())
        CropAroundDialog.save_flag = self.checkbox_2.checkState()

        theparameters = {
                        'persist_flag': CropAroundDialog.persist_flag,
                        'margin_size': CropAroundDialog.margin_size,
                        'save_flag': CropAroundDialog.save_flag}

        return theparameters

    def accept(self):
        CropAroundDialog.persist_flag = self.checkbox.checkState()
        CropAroundDialog.margin_size = self.spinbox.value()
        CropAroundDialog.save_flag = self.checkbox_2.checkState()

        self.dialog.accept()

    def reject(self):
        self.dialog.reject()