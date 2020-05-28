from pyjamas.rplugins.base import PJSPluginABC
from PyQt5 import QtCore, QtWidgets, QtGui
from pyjamas.pjscore import PyJAMAS
from pyjamas.rimage.rimutils import rimutils
import numpy
import os

class PJSPlugin(PJSPluginABC):
    def name(self) -> str:
        return "Orthogonal views"

    def run(self, parameters: dict) -> bool:
        self.xWidget = MyWidget(self.pjs)
        self.yWidget = MyWidget(self.pjs)
        self.xWidget.other = self.yWidget
        self.yWidget.other = self.xWidget

        if hasattr(self.pjs, 'slices'):
            self.x = int(self.pjs.slices.shape[1]/2)
            self.y = int(self.pjs.slices.shape[2]/2)
            
            self.sliceImage()
            self.setupUI(self.xWidget, self.yWidget)
            self.initTracker()

            self.xWidget.show()
            self.yWidget.show()
        
            try:
                self.displayImage()
            except Exception as e:
                print(e)

        return True
    
    def setupUI(self, xWid, yWid):
        xWid.setObjectName("xWidget")
        xWid.setWindowTitle("y=" + str(self.y))
        xWid.resize(max(200, self.zx.shape[1]), self.zx.shape[0] + 60)
        xWid.setWindowModality(QtCore.Qt.WindowModal)
        self.xLabel = QtWidgets.QLabel(xWid)

        yWid.setObjectName("yWidget")
        yWid.setWindowTitle("x=" + str(self.x))
        yWid.resize(max(200, self.zy.shape[1]), self.zy.shape[0] + 60)
        yWid.setWindowModality(QtCore.Qt.WindowModal)
        self.yLabel = QtWidgets.QLabel(yWid)

        self.buttonBox = QtWidgets.QDialogButtonBox(yWid)
        self.buttonBox.setGeometry(QtCore.QRect(-160, self.zy.shape[0] + 10, yWid.width() + 131, 32))
        
        self.saveYZButton = QtWidgets.QPushButton("Save YZ", yWid)
        self.saveYZButton.clicked.connect(self.saveYZ)
        self.buttonBox.addButton(self.saveYZButton, QtWidgets.QDialogButtonBox.ActionRole)

        self.saveXZButton = QtWidgets.QPushButton("Save XZ", yWid)
        self.saveXZButton.clicked.connect(self.saveXZ)
        self.buttonBox.addButton(self.saveXZButton, QtWidgets.QDialogButtonBox.ActionRole)

        #reload shortcuts
        self.xReload = QtWidgets.QShortcut(QtGui.QKeySequence(QtCore.Qt.Key_Return), self.xWidget)
        self.xReload.activated.connect(self.reloadImage)
        self.yReload = QtWidgets.QShortcut(QtGui.QKeySequence(QtCore.Qt.Key_Return), self.yWidget)
        self.yReload.activated.connect(self.reloadImage)

        #current slice
        self.lastslice = self.pjs.curslice
    
    def reloadImage(self):
        if self.pjs.curslice != self.lastslice:
            try:
                index = self.pjs.polylines[self.lastslice].index(self.tracker)
                self.pjs.polylines[self.lastslice].pop(index)
            except Exception as e:
                print(e)

            self.lastslice = self.pjs.curslice
            self.initTracker()
        
        self.x = int(self.tracker[0].x() + 2)
        self.y = int(self.tracker[0].y() + 2)

        self.xWidget.setWindowTitle("y=" + str(self.y))
        self.yWidget.setWindowTitle("x=" + str(self.x))

        self.sliceImage()
        self.displayImage()
    
    def initTracker(self):
        x = self.x
        y = self.y

        self.pjs.addPolyline([[x-2, y-2], [x-2, y+2], [x+2, y+2], [x+2, y-2], [x-2, y-2]], self.pjs.curslice)
        self.pjs._poly_ = []
        self.tracker = self.pjs.polylines[self.pjs.curslice][-1]

        if self.xWidget is not None:
            self.xWidget.tracker = self.tracker
        if self.yWidget is not None:
            self.yWidget.tracker = self.tracker
        
    def sliceImage(self):
        if self.xWidget is not None:
            self.zx = self.pjs.slices[:, self.y, :]
        else:
            self.zx = None
        
        if self.yWidget is not None:
            self.zy = self.pjs.slices[:, :, self.x]
            self.zy = self.zy.T
        else:
            self.zy = None

        if self.zx is None and self.zy is None:
            return False # what are you still doing open???
        return True     

    def displayImage(self):
        if self.xWidget is not None:
            self.xWidget.resize(max(200, self.zx.shape[1]), self.zx.shape[0] + 60)

            img_16bit_to_8bit = rimutils.stretch(self.zx, self.pjs.min_pix_percentile, self.pjs.max_pix_percentile)
            img_16bit_to_8bit = numpy.array(img_16bit_to_8bit, dtype=numpy.uint8)

            qImg = QtGui.QImage(bytes(img_16bit_to_8bit), self.zx.shape[1], self.zx.shape[0], self.zx.shape[1], QtGui.QImage.Format_Grayscale8)
            pixmap = QtGui.QPixmap.fromImage(qImg)

            self.xLabel.setGeometry(0, 0, self.zx.shape[1], self.zx.shape[0])
            self.xLabel.setPixmap(pixmap)

        if self.yWidget is not None:
            self.yWidget.resize(max(200, self.zy.shape[1]), self.zy.shape[0] + 60)

            img_16bit_to_8bit = rimutils.stretch(self.zy, self.pjs.min_pix_percentile, self.pjs.max_pix_percentile)
            img_16bit_to_8bit = numpy.array(img_16bit_to_8bit, dtype=numpy.uint8)

            qImg = QtGui.QImage(bytes(img_16bit_to_8bit), self.zy.shape[1], self.zy.shape[0], self.zy.shape[1], QtGui.QImage.Format_Grayscale8)
            pixmap = QtGui.QPixmap.fromImage(qImg)

            self.yLabel.setGeometry(0, 0, self.zy.shape[1], self.zy.shape[0])
            self.yLabel.setPixmap(pixmap)
    
    def saveYZ(self):
        fname: tuple = QtWidgets.QFileDialog.getSaveFileName(None, 'Save YZ slice ...', self.pjs.cwd,
                                                            filter='TIFF files (*.tif *.tiff)') 
        filename = fname[0]

#        filename: str = os.path.join(self.pjs.cwd, self.pjs.filename + "_" + str(self.x).zfill(5) + ".TIF")
        
        if self.zy is not None:
            rimutils.write_stack(filename, self.zy)

        return True
    
    def saveXZ(self):
        fname: tuple = QtWidgets.QFileDialog.getSaveFileName(None, 'Save XZ slice ...', self.pjs.cwd,
                                                            filter='TIFF files (*.tif *.tiff)') 
        filename = fname[0]

#        filename: str = os.path.join(self.pjs.cwd, self.pjs.filename + "_" + str(self.x).zfill(5) + ".TIF")
        
        if self.zx is not None:
            rimutils.write_stack(filename, self.zx)
        return True

class MyWidget(QtWidgets.QWidget):
    def __init__(self, pjs, parent=None):
        super(MyWidget, self).__init__(parent)
        self.pjs = pjs
        self.tracker = None
        self.other = None

    def closeEvent(self, evnt):
        if self.other is None:
            x = int(self.tracker[0].x() + 2)
            y = int(self.tracker[0].y() + 2)
            self.pjs.removePolyline(x, y, self.pjs.curslice)
        else:
            self.other.other = None

        super(MyWidget, self).closeEvent(evnt)