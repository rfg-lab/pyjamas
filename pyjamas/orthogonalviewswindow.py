from PyQt5 import QtCore, QtWidgets, QtGui
from pyjamas.rimage.rimutils import rimutils
import os
import numpy

class OrthogonalViewsWindow(object):
    def __init__(self, pjs):
        super().__init__()
        self.pjs = pjs
    
    def setupUI(self, xWid, yWid):
        self.xWindow = xWid
        self.yWindow = yWid

        self.xWindow.setObjectName("xWidget")
        self.xWindow.setWindowTitle("xz")
        self.xWindow.other = self.yWindow
        self.xWindow.setWindowModality(QtCore.Qt.WindowModal)

        self.yWindow.setObjectName("yWidget")
        self.yWindow.setWindowTitle("yz")
        self.yWindow.other = self.xWindow
        self.yWindow.setWindowModality(QtCore.Qt.WindowModal)

        self.xWindow.move(self.pjs.MainWindow.x(), self.pjs.MainWindow.y() + self.pjs.MainWindow.height())
        if os.name == "posix":
            self.yWindow.move(self.pjs.MainWindow.x() + self.pjs.MainWindow.width(), self.pjs.MainWindow.y() - 22)
        else:
            self.yWindow.move(self.pjs.MainWindow.x() + self.pjs.MainWindow.width(), self.pjs.MainWindow.y())

        self.menubarYZ = QtWidgets.QMenuBar(self.yWindow)
        self.menubarYZ.setObjectName('menubarYZ')
        self.menuYZ = QtWidgets.QMenu(self.menubarYZ)
        self.menuYZ.setObjectName('menuYZ')
        self.menuYZ.setTitle('IO')
        self.menubarYZ.addMenu(self.menuYZ)
        self.menubarYZ.setGeometry(0, 0, 1183, 22)
        self.menubarYZ.setNativeMenuBar(False)
        
        self.menubarXZ = QtWidgets.QMenuBar(self.xWindow)
        self.menubarXZ.setObjectName('menubarXZ')
        self.menuXZ = QtWidgets.QMenu(self.menubarXZ)
        self.menuXZ.setObjectName('menuXZ')
        self.menuXZ.setTitle('IO')
        self.menubarXZ.addMenu(self.menuXZ)
        self.menubarXZ.setGeometry(0, 0, 1183, 22)
        self.menubarXZ.setNativeMenuBar(False)

        actionXZ = QtWidgets.QAction('Save XZ slice', self.xWindow)
        actionXZ.triggered.connect(lambda: self.saveView(self.zx))
        actionYZ = QtWidgets.QAction('Save YZ slice', self.yWindow)
        actionYZ.triggered.connect(lambda: self.saveView(self.zy))
        self.menuXZ.addAction(actionXZ)
        self.menuYZ.addAction(actionYZ)

        self.xLabel = QtWidgets.QLabel(self.xWindow)
        self.yLabel = QtWidgets.QLabel(self.yWindow)
        
        return True

    def reloadViews(self):
        self.zx = self.pjs.slices[:, self.pjs.slicetracker[1], :]
        self.zy = self.pjs.slices[:, :, self.pjs.slicetracker[0]]
        self.zy = self.zy.T

        self.displayViews(self.zx, self.zy)
        self.pjs.repaint()

        return True

    def displayViews(self, zx, zy):
        self.xWindow.resize(zx.shape[1], zx.shape[0] + 22)
        self.xLabel.setGeometry(0, 22, zx.shape[1], zx.shape[0])
        img_16bit_to_8bit = rimutils.stretch(zx, self.pjs.min_pix_percentile, self.pjs.max_pix_percentile)
        img_16bit_to_8bit = numpy.array(img_16bit_to_8bit, dtype=numpy.uint8)
        qImg = QtGui.QImage(bytes(img_16bit_to_8bit), zx.shape[1], zx.shape[0], zx.shape[1], QtGui.QImage.Format_Grayscale8)
        pixmap = QtGui.QPixmap.fromImage(qImg)
        self.xLabel.setPixmap(pixmap)

        self.yWindow.resize(zy.shape[1], zy.shape[0] + 22)
        self.yLabel.setGeometry(0, 22, zy.shape[1], zy.shape[0])
        img_16bit_to_8bit = rimutils.stretch(zy, self.pjs.min_pix_percentile, self.pjs.max_pix_percentile)
        img_16bit_to_8bit = numpy.array(img_16bit_to_8bit, dtype=numpy.uint8)
        qImg = QtGui.QImage(bytes(img_16bit_to_8bit), zy.shape[1], zy.shape[0], zy.shape[1], QtGui.QImage.Format_Grayscale8)
        pixmap = QtGui.QPixmap.fromImage(qImg)
        self.yLabel.setPixmap(pixmap)
               
        return True
    
    def saveView(self, image_stack):
        fname: tuple = QtWidgets.QFileDialog.getSaveFileName(None, 'Save YZ slice ...', self.pjs.cwd,
                                                             filter='TIFF files (*.tif *.tiff)')
        if fname[0] == "":
            return False
        rimutils.write_stack(fname[0], image_stack)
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

