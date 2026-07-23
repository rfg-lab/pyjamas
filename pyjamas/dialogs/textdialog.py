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

from PyQt6 import QtCore, QtWidgets


class TextDialog(object):
    def __init__(self, text: str = '', title: str = ''):
        super().__init__()
        self.dialog = QtWidgets.QDialog()
        self.setupUi()
        self.textBrowser.setPlainText(text)
        self.dialog.setWindowTitle(title)
        self.result_value = False

    def setupUi(self):
        self.dialog.setObjectName("Dialog")
        self.dialog.resize(653, 459)
        self.dialog.setWindowFlags(QtCore.Qt.WindowType.CustomizeWindowHint)  # Disable maximize, minimize, close buttons - this last one can block mouse interaction with the main window.
        self.okButton = QtWidgets.QPushButton(self.dialog)
        self.okButton.setGeometry(QtCore.QRect(520, 420, 113, 32))
        self.okButton.setObjectName("okButton")
        self.textBrowser = QtWidgets.QTextBrowser(self.dialog)
        self.textBrowser.setGeometry(QtCore.QRect(20, 20, 611, 381))
        self.textBrowser.setObjectName("textBrowser")

        self.retranslateUi()
        self.okButton.clicked.connect(self.ok_button)
        QtCore.QMetaObject.connectSlotsByName(self.dialog)

    def retranslateUi(self):
        _translate = QtCore.QCoreApplication.translate
        self.dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.okButton.setText(_translate("Dialog", "Cool!"))

    def show(self):
        self.dialog.exec()

    def ok_button(self) -> bool:
        self.dialog.close()
        self.result_value = True
        return True

    def result(self) -> bool:
        return self.result_value


    def resize(self, w: int, h: int):
        self.dialog.resize(w, h)

    def parameters(self):
        return self.textBrowser.toPlainText()
