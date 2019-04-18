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
from PyQt5 import QtWidgets

from pyjamas import dialogs
from pyjamas.rcallbacks.rcallback import RCallback
from pyjamas.rutils import RUtils
class RCBTrackFiducials(RCallback):
    def cbTrackFiducials(self, firstSlice: int = None, lastSlice: int = None) -> bool:

        # If not enough parameters, open a dialog.
        if (firstSlice is False or firstSlice is None or lastSlice is False or lastSlice is None) \
                and self.pjs is not None:
            dialog = QtWidgets.QDialog()
            ui = dialogs.timepoints.TimePointsDialog()

            firstSlice = self.pjs.curslice + 1
            if self.pjs.n_frames == 1:
                lastSlice = 1
            else:
                lastSlice = self.pjs.slices.shape[0]

            ui.setupUi(dialog, firstslice=firstSlice, lastslice=lastSlice)
            dialog.exec_()
            dialog.show()
            # If the dialog was closed by pressing OK, then run the measurements.
            continue_flag = dialog.result() == QtWidgets.QDialog.Accepted
            theparameters_tuple = ui.parameters()
            theparameters = {'first': theparameters_tuple[0], 'last': theparameters_tuple[1]}

            dialog.close()

        # Otherwise, continue with the supplied parameters.
        else:
            theparameters = {'first': firstSlice, 'last': lastSlice}
            continue_flag = True

        # When you have the input parameters:
        if continue_flag:
            # Propagate forward.
            if theparameters['first'] <= theparameters['last']:
                theslicenumbers = numpy.arange(theparameters['first'] - 1, theparameters['last'])

            # Propagate backwards.
            else:
                theslicenumbers = numpy.arange(theparameters['first'] - 1, theparameters['last'] - 2, -1)

            # But DO propagate!!
            self.track_fiducials(theslicenumbers)

            self.pjs.repaint()

            return True
        else:
            return False

    def track_fiducials(self, theslices: numpy.ndarray) -> bool:
        """
        MAYBE YOU CAN DRAW SOME INSPIRATION FROM RCBEXPORTPOLYLINEANNOTATIONS.
        :param theslices:
        :return:
        """
        # Make sure that the slices are in a 1D numpy array.
        theslices = numpy.atleast_1d(theslices)
        num_slices = theslices.size

        self.pjs.statusbar.showMessage(f"Processing {num_slices - 1} images ...")

        # For every slice ...
        for i in range(num_slices):
            self.pjs.statusbar.showMessage(f"Processing image {i + 1}/{num_slices - 1} ...")

            fiducials_orig = numpy.array(self.pjs.fiducials[theslices[i]])
            fiducials_dest = numpy.array(self.pjs.fiducials[theslices[i + 1]])

            # Find distance between all pairs of fiducials.
            distance_matrix: numpy.ndarray = RUtils.point2point_distances(fiducials_orig, fiducials_dest)
            sorted_indices: numpy.ndarray = distance_matrix.argsort()

            # For each fiducials_orig[ii] select the closest fiducials_dest[jj].
            closest_fiducial_index: numpy.ndarray = sorted_indices[:, 0]

            # Deal with cases in which more than one fiducial maps to another.
            # numpy.bincount is faster!!
            theindex: numpy.ndarray, counts: int = numpy.unique(closest_fiducial_index, return_counts=True)
            conflictive_indeces = theindex[counts == 2]

            if conflictive_indeces.size > 0:
                pass
            """[x n] = mmrepeat(sort(I));
                ind_iiplus1 = x(find(n == 2)); % Points in ii+1 with two points in ii.
                if numel(ind_iiplus1) > 0
                    % Change the fiducial labels in the last time point to the consolidated ones
                    % so that the error messages make sense.
                    ud.rfiducials(1:ud.rnfiducials(ii+1), 1:2, ii+1) = pnts2;
                    for jj = 1:numel(ind_iiplus1)      
                        fprintf('Error in time point %d, fiducial %d: two fiducials from time point %d are mapped here.\n', ii, ind_iiplus1(jj), ii-1);
                    end                        
                    break;
                end"""

            # Sort fiducials_dest by I.
            """ud.rfiducials(1:ud.rnfiducials(ii+1), 1:2, ii+1) = ud.rfiducials(I, 1:2, ii+1);  """
            self.pjs.fiducials[theslices[i+1]] = fiducials_dest[closest_fiducial_index].tolist()

        self.pjs.statusbar.showMessage("Done!")

        return True
