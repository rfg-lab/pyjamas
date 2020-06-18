from PyQt5 import QtCore, QtWidgets, QtGui
from pyjamas.rimage.rimutils import rimutils
import numpy

class OrthogonalViewsWindow(object):
    def __init__(self, pjs):
        super().__init__()
        self.pjs = pjs
    
    def setupUI(self, xWid, yWid):
        xWid.setObjectName("xWidget")
        xWid.other = yWid
        xWid.setWindowModality(QtCore.Qt.WindowModal)
        self.xLabel = QtWidgets.QLabel(xWid)

        yWid.setObjectName("yWidget")
        yWid.other = xWid
        yWid.setWindowModality(QtCore.Qt.WindowModal)
        self.yLabel = QtWidgets.QLabel(yWid)

        self.buttonBox = QtWidgets.QDialogButtonBox(yWid)
        
        self.saveYZButton = QtWidgets.QPushButton("Save YZ", yWid)
        self.saveYZButton.clicked.connect(self.saveYZ)
        self.buttonBox.addButton(self.saveYZButton, QtWidgets.QDialogButtonBox.ActionRole)

        self.saveXZButton = QtWidgets.QPushButton("Save XZ", yWid)
        self.saveXZButton.clicked.connect(self.saveXZ)
        self.buttonBox.addButton(self.saveXZButton, QtWidgets.QDialogButtonBox.ActionRole)

        self.xWindow = xWid
        self.yWindow = yWid

    def displayImage(self, zx, zy):
        self.xWindow.setWindowTitle("y=" + str(self.pjs.slicetracker[1]))
        self.yWindow.setWindowTitle("x=" + str(self.pjs.slicetracker[0]))

        self.xWindow.resize(max(200, zx.shape[1]), zx.shape[0] + 60)
        img_16bit_to_8bit = rimutils.stretch(zx, self.pjs.min_pix_percentile, self.pjs.max_pix_percentile)
        img_16bit_to_8bit = numpy.array(img_16bit_to_8bit, dtype=numpy.uint8)
        qImg = QtGui.QImage(bytes(img_16bit_to_8bit), zx.shape[1], zx.shape[0], zx.shape[1], QtGui.QImage.Format_Grayscale8)
        pixmap = QtGui.QPixmap.fromImage(qImg)
        self.xLabel.setGeometry(0, 0, zx.shape[1], zx.shape[0])
        self.xLabel.setPixmap(pixmap)

        self.yWindow.resize(max(200, zy.shape[1]), zy.shape[0] + 60)
        img_16bit_to_8bit = rimutils.stretch(zy, self.pjs.min_pix_percentile, self.pjs.max_pix_percentile)
        img_16bit_to_8bit = numpy.array(img_16bit_to_8bit, dtype=numpy.uint8)
        qImg = QtGui.QImage(bytes(img_16bit_to_8bit), zy.shape[1], zy.shape[0], zy.shape[1], QtGui.QImage.Format_Grayscale8)
        pixmap = QtGui.QPixmap.fromImage(qImg)
        self.yLabel.setGeometry(0, 0, zy.shape[1], zy.shape[0])
        self.yLabel.setPixmap(pixmap)
        
        self.buttonBox.setGeometry(QtCore.QRect(-160, zy.shape[0] + 10, self.yWindow.width() + 131, 32))
    
        self.zx = zx
        self.zy = zy
    
    def saveYZ(self):
        fname: tuple = QtWidgets.QFileDialog.getSaveFileName(None, 'Save YZ slice ...', self.pjs.cwd,
                                                             filter='TIFF files (*.tif *.tiff)')
        if fname[0] == "":
            return False
        rimutils.write_stack(fname[0], self.zy)
        return True
    
    def saveXZ(self):
        fname: tuple = QtWidgets.QFileDialog.getSaveFileName(None, 'Save XZ slice ...', self.pjs.cwd,
                                                            filter='TIFF files (*.tif *.tiff)') 
        if fname[0] == "":
            return False        
        rimutils.write_stack(fname[0], self.zx)
        return True


class MyWidget(QtWidgets.QWidget):
    def __init__(self, pjs, parent=None):
        super(MyWidget, self).__init__(parent)
        self.pjs = pjs
        self.other = None

    def closeEvent(self, evnt):
        self.pjs.slicetracker = None
        self.pjs.repaint()

        super(MyWidget, self).closeEvent(evnt)
        
        if self.other is not None:
            self.other.close()

