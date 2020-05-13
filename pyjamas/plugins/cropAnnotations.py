from pyjamas.rplugins.base import PJSPluginABC
from PyQt5 import QtCore, QtGui
import numpy as np

class PJSPlugin(PJSPluginABC):
    def name(self) -> str:
        return "Crop image and annotations using drawn rectangle"

    def run(self) -> bool:
        ntp = self.pjs.n_frames

        crop_coords = self.pjs.polylines[0][-1].boundingRect().getCoords()
        crop_coords = [[np.int(crop_coords[0]), np.int(crop_coords[1])],
                       [np.int(crop_coords[2]), np.int(crop_coords[3])]]

        minx, miny = np.min(crop_coords, axis=0)
        maxx, maxy = np.max(crop_coords, axis=0)

        transform = QtGui.QTransform()
        transform.translate(-minx, -miny)

        new_polylines = [[] for ii in range(ntp)]
        new_fiducials = [[] for ii in range(ntp)]

        for ii in range(ntp):
            currFids = self.pjs.fiducials[ii]
            currPols = self.pjs.polylines[ii]
            for aFid in currFids:
                if ((minx < aFid[0]) and (maxx > aFid[0])) and ((miny < aFid[1]) and (maxy > aFid[1])):
                    fid_point = QtCore.QPointF(aFid[0], aFid[1])
                    nFid = transform.map(fid_point)
                    nFid = [int(nFid.x()), int(nFid.y())]
                    new_fiducials[ii].append(nFid)

            for aPol in currPols:
                pol_coords = aPol.boundingRect().getCoords()
                pol_coords = [[np.int(pol_coords[0]), np.int(pol_coords[1])],
                              [np.int(pol_coords[2]), np.int(pol_coords[3])]]
                pol_minx, pol_miny = np.min(pol_coords, axis=0)
                pol_maxx, pol_maxy = np.max(pol_coords, axis=0)

                if ((minx < pol_minx) and (maxx > pol_maxx)) and ((miny < pol_miny) and (maxy > pol_maxy)):
                    nPol = transform.map(aPol)
                    new_polylines[ii].append(nPol)

        self.pjs.image.cbCrop(crop_coords, False)

        self.pjs.polylines = new_polylines
        self.pjs.fiducials = new_fiducials
        self.pjs.repaint()
        print('Crop completed.')
        return True
