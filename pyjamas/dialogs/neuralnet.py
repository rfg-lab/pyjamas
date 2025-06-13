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

import os
import inspect
from functools import partial
from typing import Optional, Tuple

from PyQt6 import QtCore, QtWidgets, QtGui

from pyjamas.dialogs.classifierdialogABC import ClassifierDialogABC
from pyjamas.rimage.rimml.rimneuralnet import rimneuralnet
from pyjamas.rutils import RUtils


class NeuralNetDialog(ClassifierDialogABC):
    save_folder: str = ''
    epochs: int = rimneuralnet.EPOCHS
    learning_rate: float = rimneuralnet.LEARNING_RATE
    mini_batch_size: int = rimneuralnet.BATCH_SIZE
    erosion_width: int = rimneuralnet.EROSION_WIDTH
    step_sz: Tuple[int, int] = rimneuralnet.STEP_SIZE
    validation_split: float = rimneuralnet.VALIDATION_SPLIT
    early_stopper: dict = rimneuralnet.EARLY_STOPPER
    lr_scheduler: dict = rimneuralnet.LR_SCHEDULER
    model_checkpoint: dict = rimneuralnet.MODEL_CHECKPOINT
    logging: dict = rimneuralnet.LOGGING

    generate_notebook: bool = True
    notebook_path: str = ''

    def __init__(self):
        super().__init__()

    def setupUi(self, NNet: QtWidgets.QDialog, parameters: Optional[dict] = None):
        attributes = inspect.getmembers(NeuralNetDialog, lambda a: not (inspect.isroutine(a)))
        attributes = [a for a in attributes if not (a[0].startswith('__') and a[0].endswith('__'))]
        for a in attributes:
            if parameters is not None and parameters is not False and a in parameters:
                self.__setattr__(a, parameters[a])

        NNet.setObjectName("NNet")
        self.layout = QtWidgets.QVBoxLayout(NNet)
        NNet.setLayout(self.layout)

        # ===================================== GroupBox for Folders ===================================================

        self.groupBox_2 = QtWidgets.QGroupBox()
        self.groupBox_2.setObjectName("groupBox_2")
        self.layout_2 = QtWidgets.QVBoxLayout(self.groupBox_2)
        self.layout.addWidget(self.groupBox_2)

        self.label_ptf = QtWidgets.QLabel(self.groupBox_2)
        self.label_ptf.setObjectName("label_ptf")
        self.positive_training_folder_edit = QtWidgets.QLineEdit(self.groupBox_2)
        self.positive_training_folder_edit.setObjectName("positive_training_folder_edit")
        self.positive_training_folder_edit.setText(self.positive_training_folder)
        self.positive_training_folder_edit.setMaximumWidth(300)
        self.btnSavePositive = QtWidgets.QToolButton(self.groupBox_2)
        self.btnSavePositive.setObjectName("btnSavePositive")
        self.btnSavePositive.clicked.connect(self._open_positive_folder_dialog)
        self.ptf_layout = QtWidgets.QHBoxLayout()
        self.layout_2.addLayout(self.ptf_layout)
        self.ptf_layout.addWidget(self.label_ptf)
        self.ptf_layout.addWidget(self.positive_training_folder_edit)
        self.ptf_layout.addWidget(self.btnSavePositive)

        self.label_sf = QtWidgets.QLabel(self.groupBox_2)
        self.label_sf.setObjectName("label_sf")
        self.save_folder_edit = QtWidgets.QLineEdit(self.groupBox_2)
        self.save_folder_edit.setObjectName("save_folder_edit")
        self.save_folder_edit.setText(self.save_folder)
        self.save_folder_edit.setMaximumWidth(300)
        self.btnSaveSave = QtWidgets.QToolButton(self.groupBox_2)
        self.btnSaveSave.setObjectName("btnSavePositive")
        self.btnSaveSave.clicked.connect(self._open_save_folder_dialog)
        self.sf_layout = QtWidgets.QHBoxLayout()
        self.layout_2.addLayout(self.sf_layout)
        self.sf_layout.addWidget(self.label_sf)
        self.sf_layout.addWidget(self.save_folder_edit)
        self.sf_layout.addWidget(self.btnSaveSave)

        self.cbGenerateNotebook = QtWidgets.QCheckBox(self.groupBox_2)
        self.cbGenerateNotebook.setObjectName("cbGenerateNotebook")
        self.cbGenerateNotebook.setChecked(self.generate_notebook)
        self.notebook_path_edit = QtWidgets.QLineEdit(self.groupBox_2)
        self.notebook_path_edit.setObjectName("notebook_path_edit")
        self.notebook_path_edit.setText(self.notebook_path)
        self.notebook_path_edit.setMaximumWidth(300)
        self.notebook_path_edit.setEnabled(self.generate_notebook)
        self.btnSaveNotebook = QtWidgets.QToolButton(self.groupBox_2)
        self.btnSaveNotebook.setObjectName("btnSaveNotebook")
        self.btnSaveNotebook.clicked.connect(self._open_notebook_path_dialog)
        self.btnSaveNotebook.setEnabled(self.generate_notebook)
        self.cbGenerateNotebook.stateChanged.connect(partial(self.disable_on_uncheck, self.cbGenerateNotebook, self.notebook_path_edit))
        self.cbGenerateNotebook.stateChanged.connect(partial(self.disable_on_uncheck, self.cbGenerateNotebook, self.btnSaveNotebook))
        self.nb_layout = QtWidgets.QHBoxLayout()
        self.layout_2.addLayout(self.nb_layout)
        self.nb_layout.addWidget(self.cbGenerateNotebook)
        self.nb_layout.addWidget(self.notebook_path_edit)
        self.nb_layout.addWidget(self.btnSaveNotebook)

        # ======================== GroupBox for Network Input Size and Step Size  ======================================

        self.sizes_layout = QtWidgets.QHBoxLayout(NNet)
        self.layout.addLayout(self.sizes_layout)

        self.groupBox_3 = QtWidgets.QGroupBox(NNet)
        self.groupBox_3.setObjectName("groupBox_3")
        self.layout_3 = QtWidgets.QHBoxLayout(self.groupBox_3)
        self.sizes_layout.addWidget(self.groupBox_3)

        self.label_w = QtWidgets.QLabel(self.groupBox_3)
        self.label_w.setObjectName("label_w")
        self.lnWidth = QtWidgets.QLineEdit(self.groupBox_3)
        self.lnWidth.setObjectName("lnWidth")
        self.lnWidth.setText(str(self.train_image_size[1]))
        self.lnWidth.setMaximumWidth(50)
        self.lnHeight = QtWidgets.QLineEdit(self.groupBox_3)
        self.lnHeight.setObjectName("lnHeight")
        self.lnHeight.setText(str(self.train_image_size[0]))
        self.lnHeight.setMaximumWidth(50)
        self.label_h = QtWidgets.QLabel(self.groupBox_3)
        self.label_h.setObjectName("label_h")
        self.layout_3.addWidget(self.label_w)
        self.layout_3.addWidget(self.lnWidth)
        self.layout_3.addWidget(self.label_h)
        self.layout_3.addWidget(self.lnHeight)

        self.groupBox_6 = QtWidgets.QGroupBox(NNet)
        self.groupBox_6.setObjectName("groupBox_6")
        self.layout_6 = QtWidgets.QHBoxLayout(self.groupBox_6)
        self.sizes_layout.addWidget(self.groupBox_6)

        self.label_r = QtWidgets.QLabel(self.groupBox_6)
        self.label_r.setObjectName("label_r")
        self.lnRow = QtWidgets.QLineEdit(self.groupBox_6)
        self.lnRow.setObjectName("lnRow")
        self.lnRow.setText(str(self.step_sz[0]))
        self.lnRow.setMaximumWidth(50)
        self.lnColumn = QtWidgets.QLineEdit(self.groupBox_6)
        self.lnColumn.setObjectName("lnColumn")
        self.lnColumn.setText(str(self.step_sz[1]))
        self.lnColumn.setMaximumWidth(50)
        self.label_c = QtWidgets.QLabel(self.groupBox_6)
        self.label_c.setObjectName("label_c")
        self.layout_6.addWidget(self.label_r)
        self.layout_6.addWidget(self.lnRow)
        self.layout_6.addWidget(self.label_c)
        self.layout_6.addWidget(self.lnColumn)

        # ================================ GroupBox for Other Parameters ===============================================

        self.groupBox_5 = QtWidgets.QGroupBox(NNet)
        self.groupBox_5.setObjectName("groupBox_5")
        self.layout_5 = QtWidgets.QHBoxLayout(self.groupBox_5)
        self.layout.addWidget(self.groupBox_5)

        self.lnEpochs = QtWidgets.QLineEdit(self.groupBox_5)
        self.lnEpochs.setObjectName("lnEpochs")
        self.lnEpochs.setText(str(self.epochs))
        self.lnEpochs.setMaximumWidth(50)
        self.label_epochs = QtWidgets.QLabel(self.groupBox_5)
        self.label_epochs.setObjectName("label_epochs")
        self.lnEta = QtWidgets.QLineEdit(self.groupBox_5)
        self.lnEta.setObjectName("lnEta")
        self.lnEta.setText(str(self.learning_rate))
        self.lnEta.setMaximumWidth(50)
        self.label_lr = QtWidgets.QLabel(self.groupBox_5)
        self.label_lr.setObjectName("label_lr")
        self.lnBatchSz = QtWidgets.QLineEdit(self.groupBox_5)
        self.lnBatchSz.setObjectName("lnBatchSz")
        self.lnBatchSz.setText(str(self.mini_batch_size))
        self.lnBatchSz.setMaximumWidth(50)
        self.label_bs = QtWidgets.QLabel(self.groupBox_5)
        self.label_bs.setObjectName("label_bs")
        self.label_ew = QtWidgets.QLabel(self.groupBox_5)
        self.label_ew.setObjectName("label_ew")
        self.lnErosionWidth = QtWidgets.QLineEdit(self.groupBox_5)
        self.lnErosionWidth.setObjectName("lnErosionWidth")
        self.lnErosionWidth.setText(str(self.erosion_width))
        self.lnErosionWidth.setMaximumWidth(50)
        self.label_val = QtWidgets.QLabel(self.groupBox_5)
        self.label_val.setObjectName("label_val")
        self.lnValSplit = QtWidgets.QLineEdit(self.groupBox_5)
        self.lnValSplit.setObjectName("lnValSplit")
        self.lnValSplit.setText(str(self.validation_split))
        self.lnValSplit.setMaximumWidth(50)
        self.layout_5.addWidget(self.label_epochs)
        self.layout_5.addWidget(self.lnEpochs)
        self.layout_5.addWidget(self.label_lr)
        self.layout_5.addWidget(self.lnEta)
        self.layout_5.addWidget(self.label_bs)
        self.layout_5.addWidget(self.lnBatchSz)
        self.layout_5.addWidget(self.label_ew)
        self.layout_5.addWidget(self.lnErosionWidth)
        self.layout_5.addWidget(self.label_val)
        self.layout_5.addWidget(self.lnValSplit)

        # ============================== GroupBox with advanced options for Callbacks ==================================

        self.groupBox_7 = QtWidgets.QGroupBox(NNet)
        self.groupBox_7.setObjectName("groupBox_7")
        self.layout_7 = QtWidgets.QHBoxLayout(self.groupBox_7)
        self.layout.addWidget(self.groupBox_7)

        self.cbEarlyStopper = QtWidgets.QCheckBox(self.groupBox_7)
        self.cbEarlyStopper.setObjectName("cbEarlyStopper")
        self.cbEarlyStopper.setChecked(self.early_stopper['active'])
        self.label_patience = QtWidgets.QLabel(self.groupBox_7)
        self.label_patience.setObjectName("label_patience")
        self.lnESPatience = QtWidgets.QLineEdit(self.groupBox_7)
        self.lnESPatience.setObjectName("lnESPatience")
        self.lnESPatience.setMaximumWidth(50)
        self.lnESPatience.setText(str(self.early_stopper['kwargs']['patience']))
        self.lnESPatience.setEnabled(self.early_stopper['active'])
        self.cbEarlyStopper.stateChanged.connect(partial(self.disable_on_uncheck, self.cbEarlyStopper, self.lnESPatience))

        self.cbLRScheduler = QtWidgets.QCheckBox(self.groupBox_7)
        self.cbLRScheduler.setObjectName("cbLRScheduler")
        self.cbLRScheduler.setChecked(self.lr_scheduler['active'])
        self.label_lrpatience = QtWidgets.QLabel(self.groupBox_7)
        self.label_lrpatience.setObjectName("label_lrpatience")
        self.lnLRPatience = QtWidgets.QLineEdit(self.groupBox_7)
        self.lnLRPatience.setObjectName("lnLRPatience")
        self.lnLRPatience.setMaximumWidth(50)
        self.lnLRPatience.setText(str(self.lr_scheduler['kwargs']['patience']))
        self.lnLRPatience.setEnabled(self.lr_scheduler['active'])
        self.cbLRScheduler.stateChanged.connect(partial(self.disable_on_uncheck, self.cbLRScheduler, self.lnLRPatience))

        self.cbModelCheckpoint = QtWidgets.QCheckBox(self.groupBox_7)
        self.cbModelCheckpoint.setObjectName("cbModelCheckpoint")
        self.cbModelCheckpoint.setChecked(self.model_checkpoint['active'])
        self.cbCkptBestOnly = QtWidgets.QCheckBox(self.groupBox_7)
        self.cbCkptBestOnly.setObjectName("cbCkptBestOnly")
        self.cbCkptBestOnly.setChecked(self.model_checkpoint['kwargs']['save_best_only'])
        self.cbModelCheckpoint.stateChanged.connect(partial(self.disable_on_uncheck, self.cbModelCheckpoint, self.cbCkptBestOnly))

        self.cbLogging = QtWidgets.QCheckBox(self.groupBox_7)
        self.cbLogging.setObjectName("cbLogging")
        self.cbLogging.setChecked(self.logging['active'])

        self.column1 = QtWidgets.QVBoxLayout()
        self.layout_7.addLayout(self.column1)
        self.column1.addWidget(self.cbEarlyStopper)
        self.column1.addWidget(self.cbLRScheduler)
        self.column1.addWidget(self.cbModelCheckpoint)
        self.column1.addWidget(self.cbLogging)
        self.column1.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop)

        self.column2 = QtWidgets.QVBoxLayout()
        self.layout_7.addLayout(self.column2)
        self.column2.addWidget(self.label_patience)
        self.column2.addWidget(self.label_lrpatience)
        self.column2.addWidget(self.cbCkptBestOnly)
        self.column2.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop)

        self.column3 = QtWidgets.QVBoxLayout()
        self.layout_7.addLayout(self.column3)
        self.column3.addWidget(self.lnESPatience)
        self.column3.addWidget(self.lnLRPatience)
        self.column3.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop)

        self.layout_7.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeft)

        # ======================================== Accept or Reject Buttons ============================================

        self.buttonBox = QtWidgets.QDialogButtonBox()
        self.buttonBox.setOrientation(QtCore.Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.StandardButton.Cancel | QtWidgets.QDialogButtonBox.StandardButton.Ok)
        self.buttonBox.setObjectName("buttonBox")
        self.layout.addWidget(self.buttonBox)

        self.retranslateUi(NNet)
        self.buttonBox.accepted.connect(NNet.accept)
        self.buttonBox.rejected.connect(NNet.reject)
        QtCore.QMetaObject.connectSlotsByName(NNet)

    def retranslateUi(self, CNN):
        _translate = QtCore.QCoreApplication.translate
        CNN.setWindowTitle(_translate("NNet", "Train network"))
        self.groupBox_2.setTitle(_translate("NNet", "Project files"))
        self.label_ptf.setText(_translate("NNet", "training image folder"))
        self.label_sf.setText(_translate("NNet", "save folder"))
        self.btnSavePositive.setText(_translate("NNet", "..."))
        self.btnSaveSave.setText(_translate("NNet", "..."))
        self.cbGenerateNotebook.setText(_translate("NNet", "generate training notebook"))
        self.btnSaveNotebook.setText(_translate("NNet", "..."))
        self.groupBox_3.setTitle(_translate("NNet", "Network input size"))
        self.label_w.setText(_translate("NNet", "width"))
        self.label_h.setText(_translate("NNet", "height"))
        self.groupBox_5.setTitle(_translate("NNet", "Other parameters"))
        self.label_epochs.setText(_translate("NNet", "epochs"))
        self.label_lr.setText(_translate("NNet", "learning rate"))
        self.groupBox_6.setTitle(_translate("NNet", "Subimage size (testing)"))
        self.label_r.setText(_translate("NNet", "rows"))
        self.label_c.setText(_translate("NNet", "columns"))
        self.label_bs.setText(_translate("NNet", "batch size"))
        self.label_ew.setText(_translate("NNet", "erosion width"))
        self.label_val.setText(_translate("NNet", "validation split"))
        self.cbEarlyStopper.setText(_translate("NNet", "early stopping"))
        self.label_patience.setText(_translate("NNet", "patience"))
        self.cbLRScheduler.setText(_translate("NNet", "learning rate scheduler"))
        self.label_lrpatience.setText(_translate("NNet", "patience"))
        self.cbModelCheckpoint.setText(_translate("NNet", "save model checkpoints"))
        self.cbCkptBestOnly.setText(_translate("NNet", "save best weights only"))
        self.cbLogging.setText(_translate("NNet", "log training progress"))

    def parameters(self) -> dict:
        # os.path.join(self.positive_training_folder, '') adds a slash at the end of the filename.
        self.positive_training_folder = os.path.join(self.positive_training_folder_edit.text(), '')
        self.save_folder = os.path.join(self.save_folder_edit.text(), '')

        # Because of the U-Net architecture, input layer dimensions must be divisible by 16 to avoid issues.
        input_size = (int(self.lnHeight.text()), int(self.lnWidth.text()))
        height = (input_size[0] // 16) * 16 if input_size[0] % 16 else input_size[0]
        width = (input_size[1] // 16) * 16 if input_size[1] % 16 else input_size[1]
        self.train_image_size = (height, width)

        self.step_sz = (int(self.lnRow.text()), int(self.lnColumn.text()))
        self.epochs = int(self.lnEpochs.text())
        self.learning_rate = float(self.lnEta.text())
        self.mini_batch_size = int(self.lnBatchSz.text())
        self.erosion_width = int(self.lnErosionWidth.text())
        self.generate_notebook = self.cbGenerateNotebook.isChecked()
        self.notebook_path = self.notebook_path_edit.text()
        self.validation_split = float(self.lnValSplit.text())

        self.early_stopper['active'] = self.cbEarlyStopper.isChecked()
        self.early_stopper['kwargs']['patience'] = int(self.lnESPatience.text())
        self.lr_scheduler['active'] = self.cbLRScheduler.isChecked()
        self.lr_scheduler['kwargs']['patience'] = int(self.lnLRPatience.text())
        self.model_checkpoint['active'] = self.cbModelCheckpoint.isChecked()
        self.model_checkpoint['kwargs']['save_best_only'] = self.cbCkptBestOnly.isChecked()
        self.logging['active'] = self.cbLogging.isChecked()

        attributes = inspect.getmembers(NeuralNetDialog, lambda a: not (inspect.isroutine(a)))
        attributes = [a for a in attributes if not (a[0].startswith('__') and a[0].endswith('__'))]
        return_dict = {}
        for a in attributes:
            return_dict[a] = self.__getattribute__(a)

        return return_dict

    def _open_notebook_path_dialog(self) -> bool:
        start_folder = self.notebook_path_edit.text() if self.notebook_path_edit.text() != '' else self.positive_training_folder_edit.text() if self.positive_training_folder_edit.text() != '' else self.notebook_path
        folder = RUtils.open_folder_dialog(f"Results folder", start_folder)

        if folder == '' or folder is False:
            return False

        self.notebook_path_edit.setText(folder)

        return True

    def _open_save_folder_dialog(self) -> bool:
        folder = RUtils.open_folder_dialog("Save folder", self.save_folder)

        if folder == '' or folder is False or self.save_folder_edit is None:
            return False

        self.save_folder_edit.setText(folder)
        return True

    @staticmethod
    def disable_on_uncheck(widget1: QtWidgets.QCheckBox, widget2: QtWidgets.QWidget):
        if widget1.isChecked():
            widget2.setEnabled(True)
        else:
            widget2.setEnabled(False)
