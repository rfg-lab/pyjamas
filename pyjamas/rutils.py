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

from __future__ import annotations

import csv
import gzip
from itertools import chain
import os.path
import pickle
import re
from typing import Iterable, List, Optional, Tuple

import numpy
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from PyQt6 import QtGui, QtWidgets, QtCore
from scipy.spatial import ConvexHull, Delaunay
from scipy.spatial.distance import cdist

import shapely.geometry


class RUtils:
    """
    def qpolygonf2polygon(cls, aqpolygonf: QtGui.QPolygonF) -> shapely.geometry.Polygon
    def qpolygonf2list(cls, aqpolygonf: QtGui.QPolygonF) -> list
    def qpolygonfs2coordinatelists(cls, theqpolygonfs: List[List[QtQui.QPolygonF]]) -> List[List[int]]
    def list2qpolygonf(cls, alist: list) -> QtGui.QPolygonF
    def qpolygonf2ndarray(cls, aqpolygonf: QtGui.QPolygonF) -> numpy.ndarray
    def isnumeric(cls, obj: object) -> bool
    def isperipheralpoint(cls, point_array: numpy.ndarray, index: int, concave_hull: bool = False,
                          alpha: float = -1.) -> bool
    def circumcircle(cls, points: numpy.ndarray, simplex: numpy.ndarray) -> ((numpy.float, numpy.float), numpy.float)
    def circumcircle_radius(cls, points: numpy.ndarray, simplex: numpy.ndarray) -> float
    def squared_norm(cls, v)
    def concave_hull(cls, point_array: numpy.ndarray, alpha: float) -> numpy.ndarray
    def parse_range_list(cls, rl: str) -> List[int]
    def parse_2integer_tuple(cls, rl: str) -> Tuple[int, int]
    def pjsfiducials_to_array(cls, fiducials: List) -> numpy.ndarray
    def func_exp_2params(cls, x: numpy.ndarray, coeffs: Tuple[float, float]) -> numpy.ndarray
    def func_exp_3params(cls, x: numpy.ndarray, coeffs: Tuple[float, float, float]) -> numpy.ndarray
    def residuals(cls, coeffs, model, y, t)
    def extract_file_paths(cls, folder_name: str, extensions: List[str]) -> List[str]
    def compare_dicts(cls, dic1: dict, dic2: dict, tolerance: Optional[float]==0.) -> bool
    def plotly_lineplot_withbands(cls, df: pd.DataFrame, hex_palette = px.colors.qualitative.D3, group_feature: str = 'experimental group', x_feature: str = 'time (min)', y_feature: str = 'mean', err_feature = 'sem', alpha: float = 0.2) -> go.Figure
    def plotly_boxplot(cls, df: pd.DataFrame, hex_palette = px.colors.qualitative.D3, x_feature: str = 'experimental group', y_feature: str = None, plot_style: str = 'box') -> go.Figure
    def plotly_format_figure(cls, afigure, x_range: tuple = (None, None), y_range: tuple = (None, None), y_label: str = '')
    def export_marimo_to_ipynb(cls, input_path, output_path)
    """

    DEFAULT_PICKLE_PROTOCOL: int = 3

    @classmethod
    def qpolygonf2polygon(cls, aqpolygonf: QtGui.QPolygonF) -> shapely.geometry.Polygon:
        if aqpolygonf is False or type(aqpolygonf) != QtGui.QPolygonF:
            return shapely.geometry.Polygon(None)

        qpointf_list = list(aqpolygonf)

        point_list = [[qpointf.x(), qpointf.y()] for qpointf in qpointf_list]

        # If only two points were provided, duplicate the last point.
        if len(point_list) < 3:
            point_list.append(point_list[-1].copy())

        return shapely.geometry.Polygon(point_list)

    @classmethod
    def qpolygonf2list(cls, aqpolygonf: QtGui.QPolygonF) -> list:
        if aqpolygonf is False or type(aqpolygonf) != QtGui.QPolygonF:
            return []

        qpointf_list = list(aqpolygonf)

        return [[qpointf.x(), qpointf.y()] for qpointf in qpointf_list]

    @classmethod
    def qpolygonfs2coordinatelists(cls, theqpolygonfs: List[List[QtGui.QPolygonF]]) -> List[List[int]]:
        polyline_list = [[] for _ in theqpolygonfs]
        for iframe, theframepolylines in enumerate(theqpolygonfs):
            for thepolyline in theframepolylines:
                polyline_list[iframe].append(RUtils.qpolygonf2list(thepolyline))

        return polyline_list

    @classmethod
    def qpolygonf2ndarray(cls, aqpolygonf: QtGui.QPolygonF) -> numpy.ndarray:
        return numpy.asarray(RUtils.qpolygonf2list(aqpolygonf))

    @classmethod
    def ndarray2qpolygonf(cls, andarray: numpy.ndarray) -> QtGui.QPolygonF:
        thepolyline = QtGui.QPolygonF()
        for thepoint in andarray:
            thepolyline.append(QtCore.QPointF(thepoint[0], thepoint[1]))
        return thepolyline

    @classmethod
    def list2qpolygonf(cls, alist: list) -> QtGui.QPolygonF:
        thepolyline = QtGui.QPolygonF()
        for thepoint in alist:
            thepolyline.append(QtCore.QPointF(thepoint[0], thepoint[1]))
        return thepolyline

    @classmethod
    def isperipheralpoint(cls, point_array: numpy.ndarray, index: int, concave_hull: bool = False,
                          alpha: float = -1.) -> bool:

        """
        Checks if a point is in the convex/concave hull of a point array.
        (aka alpha shape - https://plot.ly/python/alpha-shapes/)
        :param point_array:
        :param index:
        :param concave_hull:
        :param alpha:
        :return:
        """

        if index < 0 or index >= len(point_array):
            return False

        if concave_hull:
            hull = cls.concave_hull(point_array, alpha)

        else:
            hull = ConvexHull(point_array)

        return index in hull.vertices

    @classmethod
    def circumcircle(cls, points: numpy.ndarray, simplex: numpy.ndarray) -> ((float, float), float):
        """
        A circle which passes through all three vertices of a triangle. Also "Circumscribed circle".
        Blatantly stolen from plotly: https://plot.ly/python/alpha-shapes/


        This function returns exactly the same radius value as the circumcircle, with a tiny bit less precision,
        but this one is one order of magnitude slower (100 us vs 10 us).

        :param points: a numpy.ndarray of points
        :param simplex: three indexes into the points array for the three vertices of a triangle
        :return: the center and the radius of the circumcircle for the triangle defined by simplex
        """
        A = [points[simplex[k]] for k in range(3)]  # [pnt1, pnt2, pnt3] of a triangle
        M = [[1.0] * 4]  # [[1.0, 1.0, 1.0, 1.0]]
        M += [[cls.squared_norm(A[k]), A[k][0], A[k][1], 1.0] for k in range(
            3)]  # [[1.0, 1.0, 1.0, 1.0], [norm2_pnt1, pnt1_x, pnt1_y, 1.0], [norm2_pnt2, pnt2_x, pnt2_y, 1.0], [norm2_pnt3, pnt3_x, pnt3_y, 1.0]]
        M = numpy.asarray(M, dtype=numpy.float32)
        S = numpy.array([0.5 * numpy.linalg.det(M[1:, [0, 2, 3]]), -0.5 * numpy.linalg.det(M[1:, [0, 1, 3]])])
        a = numpy.linalg.det(M[1:, 1:])
        b = numpy.linalg.det(M[1:, [0, 1, 2]])
        return S / a, numpy.sqrt(
            b / a + cls.squared_norm(S) / a ** 2)  # center=S/a, radius=numpy.sqrt(b/a+sq_norm(S)/a**2)

    @classmethod
    def circumcircle_radius(cls, points: numpy.ndarray, simplex: numpy.ndarray) -> float:
        """
        Radius of the circumcircle for the triangle defined by the 3 points indexed by the elements in simplex.
        Stolen from https://stackoverflow.com/questions/23073170/calculate-bounding-polygon-of-alpha-shape-from-the-delaunay-triangulation/23073229#comment35336369_23073229

        See also www.mathalino.com/reviewer/derivation-of-formulas/derivation-of-formula-for-radius-of-circumcircle

        This function returns exactly the same value as the circumcircle, with a tiny bit more precision, but this
        one is one order of magnitude faster (10 us vs 100 us).

        :param points: a numpy.ndarray of points
        :param simplex: three indexes into the points array for the three vertices of a triangle
        :return: the center of the circumcircle for the triangle defined by simplex
        """
        pa: numpy.ndarray = points[simplex[0]]
        pb: numpy.ndarray = points[simplex[1]]
        pc: numpy.ndarray = points[simplex[2]]

        a: float = numpy.sqrt((pa[0] - pb[0]) ** 2 + (pa[1] - pb[1]) ** 2)
        b: float = numpy.sqrt((pb[0] - pc[0]) ** 2 + (pb[1] - pc[1]) ** 2)
        c: float = numpy.sqrt((pc[0] - pa[0]) ** 2 + (pc[1] - pa[1]) ** 2)
        s: float = (a + b + c) / 2.0
        area: float = numpy.sqrt(s * (s - a) * (s - b) * (s - c))

        return a * b * c / (4.0 * area)

    @classmethod
    def squared_norm(cls, v):  # squared norm
        return numpy.linalg.norm(v) ** 2

    @classmethod
    def concave_hull(cls, point_array: numpy.ndarray, alpha: float) -> numpy.ndarray:
        """
        Returns points in the concave hull (with no particular order).

        :param point_array:
        :param alpha:
        :return:
        """

        delaunay_triang = Delaunay(point_array)
        simplices = delaunay_triang.simplices  # indices of the points forming the triangles.

        hull_edges = []

        for thetriangle in simplices:
            radius_circumcircle = cls.circumcircle_radius(point_array, thetriangle)

            if radius_circumcircle < alpha:
                cls.__add_edge_to_concave_hull__(hull_edges, thetriangle[0], thetriangle[1])
                cls.__add_edge_to_concave_hull__(hull_edges, thetriangle[1], thetriangle[2])
                cls.__add_edge_to_concave_hull__(hull_edges, thetriangle[2], thetriangle[0])

        return numpy.asarray(numpy.unique(hull_edges))

    @staticmethod
    def __add_edge_to_concave_hull__(hull_edges: list, idx1: int, idx2: int) -> bool:
        # If we are adding an edge for the second time, that means that it belongs to two triangles, and in that
        # case it does not belong to the hull. Remove it.
        if [idx1, idx2] in hull_edges:
            hull_edges.remove([idx1, idx2])
        elif [idx2, idx1] in hull_edges:
            hull_edges.remove([idx2, idx1])

        # Otherwise, add the edge to the hull.
        else:
            hull_edges.append([idx1, idx2])

        return True

    @staticmethod
    def __parse_range__(r: str) -> Iterable[int]:
        """
        Finds positive integers before and after a hyphen.
        :param r: a string with one hyphen in (e.g. '15-18')
        :return: iterable going from first to last in the string (inclusive).
        """
        if len(r) == 0:
            return []

        parts = r.split("-")
        if len(parts) > 2:
            raise ValueError("Invalid range: {}".format(r))
        return range(int(parts[0]), int(parts[-1]) + 1)

    @classmethod
    def parse_range_list(cls, rl: str) -> List[int]:
        """
        Splits the input chain in comma-separated segments.
        Runs __parse_range__ on each segment.
        Returns a sorted list with all the ranges.

        :param rl: a range-string (e.g.: '0, 2, 4-10, 15').
        :return: a list of sorted indices.
        """
        return sorted(set(chain.from_iterable(map(cls.__parse_range__, rl.split(",")))))

    @classmethod
    def parse_2integer_tuple(cls, rl: str) -> Tuple[int, int]:
        """
        Converts a string representing a two-integer tuple into the tuple itself.
        :param rl: a string representing a 2-element tuple (e.g.: '(0, 23)')).
                   Single element tuples with a comma are valid (e.g.: '(0, )'.
        :return: a 2-element tuple (e.g.: (0, 23)).
        """
        if len(rl) == 0:
            raise ValueError(f"Invalid 2-element tuple: {rl}.")

        parts = rl.split(",")
        if len(parts) != 2:
            raise ValueError(f"Invalid 2-element tuple: {rl}.")

        output: Tuple = ()

        try:
            n1: int = int(parts[0][1:])
        except ValueError:
            raise ValueError(f"Invalid 2-element tuple: {rl}.")

        try:
            n2: int = int(parts[1][:-1])
            output = (n1, n2)
        except ValueError:
            output = (n1, )

        return output


    @classmethod
    def natural_sort(cls, s):
        nsre = re.compile('([0-9]+)')
        return [int(text) if text.isdigit() else text.lower()
                for text in re.split(nsre, s)]

    @classmethod
    def point2point_distances(cls, points_orig: numpy.ndarray, points_dest: numpy.ndarray) -> numpy.ndarray:
        return cdist(points_orig, points_dest, 'euclidean')

    @classmethod
    def open_folder_dialog(cls, title: str, starting_folder: str) -> str:
        return QtWidgets.QFileDialog.getExistingDirectory(None, title, starting_folder)

    @classmethod
    def write_dict_csv(cls, filename: Optional[str] = None, adictionary: Optional[dict] = None) -> bool:
        """
        DELETE THIS METHOD?
        :param filename:
        :param adictionary:
        :return:
        """
        if filename == '' or filename is None or filename is False or adictionary is None or adictionary is False:
            return False

        # Make sure file extension is .csv.
        thefile, extension = os.path.splitext(filename)
        if extension != '.csv':
            filename = thefile + '.csv'

        with open(filename, "w") as fh:
            writer = csv.writer(fh)

            for akey, avalue in adictionary.items():
                writer.writerow([akey])  # Putting a string in a list is the way to write the entire string into a single cell. Otherwise, each character in the string is written in a different cell.

                if type(avalue) == list:
                    writer.writerow(avalue)
                else:
                    writer.writerow([avalue])
        return True

    @classmethod
    def read_csv_dict(cls, filename: Optional[str] = None) -> dict:
        """
        DELETE THIS METHOD?
        :param filename:
        :return:
        """
        if filename == '' or filename is None or filename is False:
            return None

        if not os.path.exists(filename):
            return None

        thedict: dict = {}

        with open(filename, "r") as fh:
            reader = csv.reader(fh)

            for akey in reader:
                avalue = next(reader)
                thedict[akey] = [avalue]

        print(thedict)

        return thedict

    @classmethod
    def set_extension(cls, filename: str, extension: str) -> str:
        """
        Generates a string based on filename that concludes in the desired extension.
        If the filename string already had an extension, it will be substituted with
        the provided one.

        :param filename:
        :param extension:
        :return:
        """
        # Make sure file extension is extension.
        thefile, old_ext = os.path.splitext(filename)
        if old_ext != extension:
            return thefile + extension
        else:
            return filename

    @classmethod
    def pickle_this(cls, an_object: object, filename: str, pickle_protocol = DEFAULT_PICKLE_PROTOCOL) -> bool:
        """
        Saves a python object into a file after zipping.
        Sample use: saving scikit-learn classifiers after they have been trained.

        :param an_object: object to zip and pickle.
        :param filename: include the desired extension!
        :return:
        """
        fh = None

        with gzip.open(filename, "wb") as fh:
            pickle.dump(an_object, fh, pickle_protocol)

        return True

    @classmethod
    def pjsfiducials_to_array(cls, fiducials: List) -> numpy.ndarray:
        """
        Converts a list of fiducials from PyJAMAS (a sparse list) into a numpy.ndarray with a constant
        number of elements.

        Empty space in the array is filled with -1 (if we used nans, the array
        would be of type float and take up a lot more space; this is because ndarrays can only
        contain one data type and type(numpy.nan) returns float).

        :param fiducials:
        :return:
        """
        # Find dimension with the most elements.
        n_fiducials_per_slice = [len(a_slice) for a_slice in fiducials]
        max_n_fiducials: int = max(n_fiducials_per_slice)
        n_slices = len(fiducials)


        coordinates: numpy.ndarray = numpy.full((n_slices, max_n_fiducials, 2), -1, dtype=int)

        for a_slice in range(n_slices):
            if n_fiducials_per_slice[a_slice] > 0:
                coordinates[a_slice, 0:n_fiducials_per_slice[a_slice], :] = fiducials[a_slice]

        return coordinates

    @classmethod
    def func_exp_2params(cls, x: numpy.ndarray, coeffs: Tuple[float, float]) -> numpy.ndarray:
        return coeffs[0] * numpy.exp(-x / coeffs[1])

    @classmethod
    def func_exp_3params(cls, x: numpy.ndarray, coeffs: Tuple[float, float, float]) -> numpy.ndarray:
        return coeffs[0] * numpy.exp(- x / coeffs[1]) + coeffs[2]

    @classmethod
    def residuals(cls, coeffs, model, y, t):
        return y - model(t, coeffs)

    @classmethod
    def extract_file_paths(cls, folder_name: str, extensions: List[str]) -> List[str]:
        """
        Returns a list with the complete path of all the files within folder_name with an extension in extensions.
        The list is sorted in ascending order using sorted.
        :param folder_name: str
        :param extensions: List[str]
        :return: List[str]
        """
        file_list: List[str] = []

        if folder_name == '' or folder_name is False or folder_name == []:
            return file_list

        if extensions == [] or extensions is False:
            return file_list

        for root, dirs, files in os.walk(folder_name):
            for a_file in files:
                file_name, file_ext = os.path.splitext(a_file)

                # Take only non-hidden files with the correct extension.
                if file_name[0] != '.' and file_ext in extensions:
                    file_list.append(os.path.join(root, a_file))

        return sorted(file_list)

    @classmethod
    def bicubic_interpolation(cls, xi, yi, zi, xnew, ynew):
        # check sorting
        if numpy.any(numpy.diff(xi) < 0) and numpy.any(numpy.diff(yi) < 0) and \
                numpy.any(numpy.diff(xnew) < 0) and numpy.any(numpy.diff(ynew) < 0):
            raise ValueError('data are not sorted')

        if zi.shape != (xi.size, yi.size):
            raise ValueError('zi is not set properly use numpy.meshgrid(xi, yi)')

        z = numpy.zeros((xnew.size, ynew.size))

        for n, x in enumerate(xnew):
            for m, y in enumerate(ynew):

                if xi.min() <= x <= xi.max() and yi.min() <= y <= yi.max():

                    i = numpy.searchsorted(xi, x) - 1
                    j = numpy.searchsorted(yi, y) - 1

                    x1 = xi[i]
                    x2 = xi[i + 1]

                    y1 = yi[j]
                    y2 = yi[j + 1]

                    px = (x - x1) / (x2 - x1)
                    py = (y - y1) / (y2 - y1)

                    f00 = zi[i - 1, j - 1]  # row0 col0 >> x0,y0
                    f01 = zi[i - 1, j]  # row0 col1 >> x1,y0
                    f02 = zi[i - 1, j + 1]  # row0 col2 >> x2,y0

                    f10 = zi[i, j - 1]  # row1 col0 >> x0,y1
                    f11 = zi[i, j]  # row1 col1 >> x1,y1
                    f12 = zi[i, j + 1]  # row1 col2 >> x2,y1

                    f20 = zi[i + 1, j - 1]  # row2 col0 >> x0,y2
                    f21 = zi[i + 1, j]  # row2 col1 >> x1,y2
                    f22 = zi[i + 1, j + 1]  # row2 col2 >> x2,y2

                    if 0 < i < xi.size - 2 and 0 < j < yi.size - 2:

                        f03 = zi[i - 1, j + 2]  # row0 col3 >> x3,y0

                        f13 = zi[i, j + 2]  # row1 col3 >> x3,y1

                        f23 = zi[i + 1, j + 2]  # row2 col3 >> x3,y2

                        f30 = zi[i + 2, j - 1]  # row3 col0 >> x0,y3
                        f31 = zi[i + 2, j]  # row3 col1 >> x1,y3
                        f32 = zi[i + 2, j + 1]  # row3 col2 >> x2,y3
                        f33 = zi[i + 2, j + 2]  # row3 col3 >> x3,y3

                    elif i <= 0:

                        f03 = f02  # row0 col3 >> x3,y0

                        f13 = f12  # row1 col3 >> x3,y1

                        f23 = f22  # row2 col3 >> x3,y2

                        f30 = zi[i + 2, j - 1]  # row3 col0 >> x0,y3
                        f31 = zi[i + 2, j]  # row3 col1 >> x1,y3
                        f32 = zi[i + 2, j + 1]  # row3 col2 >> x2,y3
                        f33 = f32  # row3 col3 >> x3,y3             

                    elif j <= 0:

                        f03 = zi[i - 1, j + 2]  # row0 col3 >> x3,y0

                        f13 = zi[i, j + 2]  # row1 col3 >> x3,y1

                        f23 = zi[i + 1, j + 2]  # row2 col3 >> x3,y2

                        f30 = f20  # row3 col0 >> x0,y3
                        f31 = f21  # row3 col1 >> x1,y3
                        f32 = f22  # row3 col2 >> x2,y3
                        f33 = f23  # row3 col3 >> x3,y3


                    elif i == xi.size - 2 or j == yi.size - 2:

                        f03 = f02  # row0 col3 >> x3,y0

                        f13 = f12  # row1 col3 >> x3,y1

                        f23 = f22  # row2 col3 >> x3,y2

                        f30 = f20  # row3 col0 >> x0,y3
                        f31 = f21  # row3 col1 >> x1,y3
                        f32 = f22  # row3 col2 >> x2,y3
                        f33 = f23  # row3 col3 >> x3,y3

                    Z = numpy.array([f00, f01, f02, f03,
                                  f10, f11, f12, f13,
                                  f20, f21, f22, f23,
                                  f30, f31, f32, f33]).reshape(4, 4).transpose()

                    X = numpy.tile(numpy.array([-1, 0, 1, 2]), (4, 1))
                    X[0, :] = X[0, :] ** 3
                    X[1, :] = X[1, :] ** 2
                    X[-1, :] = 1

                    Cr = Z @ numpy.linalg.inv(X)
                    R = Cr @ numpy.array([px ** 3, px ** 2, px, 1])

                    Y = numpy.tile(numpy.array([-1, 0, 1, 2]), (4, 1)).transpose()
                    Y[:, 0] = Y[:, 0] ** 3
                    Y[:, 1] = Y[:, 1] ** 2
                    Y[:, -1] = 1

                    Cc = numpy.linalg.inv(Y) @ R

                    z[n, m] = (Cc @ numpy.array([py ** 3, py ** 2, py, 1]))

        return z

    @classmethod
    def convertPoints2BndBox(cls, points: numpy.ndarray) -> Tuple[int, int, int, int]:
        xmin = float('inf')
        ymin = float('inf')
        xmax = float('-inf')
        ymax = float('-inf')
        for p in points:
            x = p[0]
            y = p[1]
            xmin = min(x, xmin)
            ymin = min(y, ymin)
            xmax = max(x, xmax)
            ymax = max(y, ymax)

        # Martin Kersner, 2015/11/12
        # 0-valued coordinates of BB caused an error while
        # training faster-rcnn object detector.
        xmin = max(xmin, 1)
        ymin = max(ymin, 1)
        return int(xmin), int(ymin), int(xmax), int(ymax)

    @classmethod
    def subpix_fit_parabola_max(cls, p_max: Tuple[int, float], p_left: Tuple[int, float], p_right: Tuple[int, float]) -> Tuple[float, float]:
        """
        Fits a two-dimensional parabola to three points.

        :param p_max: (coordinate, value) tuple corresponding to the maximum of the parabola.
        :param p_left: (coordinate, value) tuple corresponding to a point to one side of the maximum.
        :param p_right: (coordinate, value) tuple corresponding to a point to the other side of the maximum.
        :return: (coordinate, value) tuple corresponding to the subpixel-resolved maximum of the parabola and its value.
        """

        """This is really just a simple linear algebra problem, so you can do the calculation symbolically. When you 
        substitute in the x and y values of your three points, you 'll get three linear equations in three unknowns.

        Ax1 ^ 2 + Bx1 + C = y1
        Ax2 ^ 2 + Bx2 + C = y2
        Ax3 ^ 2 + Bx3 + C = y3"""

        denom: float = (p_left[0] - p_max[0]) * (p_left[0] - p_right[0]) * (p_max[0] - p_right[0])

        A: float = (p_right[0] * (p_max[1] - p_left[1]) + p_max[0] * (p_left[1] - p_right[1]) + p_left[0] * (p_right[1] - p_max[1])) / denom
        B: float = ((p_right[0] * p_right[0]) * (p_left[1] - p_max[1]) + (p_max[0] * p_max[0]) * (p_right[1] - p_left[1]) + (p_left[0] * p_left[0]) * (p_max[1] - p_right[1])) / denom
        C: float = (p_max[0] * p_right[0] * (p_max[0] - p_right[0]) * p_left[1] + p_right[0] * p_left[0] * (p_right[0] - p_left[0]) * p_max[1] + p_left[0] * p_max[0] * (
                    p_left[0] - p_max[0]) * p_right[1]) / denom

        coordinate = -B / (2 * A)
        value = C - (B * B) / (4 * A)

        return coordinate, value

    @classmethod
    def isnumeric(cls, obj: object) -> bool:
        return isinstance(obj, (int, float, complex)) and not isinstance(obj, bool)

    @classmethod
    def compare_dicts(cls, d1: dict, d2: dict, tolerance: Optional[float] = 0.01) -> bool:
        if d1.keys() != d2.keys():
            return False

        # Extract values, ensuring they are in the same order
        keys = sorted(d1.keys())  # Sorting ensures order is the same for both
        num_vals1 = numpy.array([d1[k] for k in keys if cls.isnumeric(d1[k])])
        other_vals1 = [d1[k] for k in keys if not cls.isnumeric(d1[k])]
        num_vals2 = numpy.array([d2[k] for k in keys if cls.isnumeric(d2[k])])
        other_vals2 = [d2[k] for k in keys if not cls.isnumeric(d2[k])]

        return numpy.allclose(num_vals1, num_vals2, rtol=0.0, atol=tolerance) and other_vals1 == other_vals2

    @classmethod
    def plotly_lineplot_witherrors(cls, df: pd.DataFrame, group_feature: str = 'experimental group', x_feature: str = 'time (min)', y_feature: str = None, summary_feature: str = 'mean', err_feature: str = 'sem', err_style: str = 'band', hex_palette = px.colors.qualitative.D3, alpha: float = 0.2) -> go.Figure:
        """
        Generates a line plot using plotly. Data are grouped based on a data frame column and an error is calculated
        and displayed.

        :param df: pandas DataFrame containing the data to be plotted.
        :param group_feature: string containing the name of the data frame column to be used to group the data
            (e.g. a group name, 'water', 'control', 'treated').
        :param x_feature: string containing the name of the data frame column to be plotted on the X axis (e.g. 'time')
        :param y_feature: string containing the name of the data frame column to be plotted on the Y axis
            (e.g. a certain measurement, 'area', 'perimeter', etc.).
        :param summary_feature: string containing the feature to plot to summarize each group. One of 'mean', 'median',
            'min', 'max', ... for a full list, check potential inputs for the pandas .agg() method.
        :param err_feature: string containing the feature to plot as the error within each group. One of 'std', 'sem',
            ... for a full list, check potential inputs for the pandas .agg() method.
        :param err_style: one of 'band' or 'bars'.
        :param hex_palette: color palette to use to display each of the groups.
        :param alpha: float (0.0-1.0) indicating the transparency level for error bands/bars.
        :return: plotly figure
        """

        afigure = go.Figure()

        thedata = (
            df.groupby([x_feature, group_feature], sort=False)[y_feature]
                .agg([summary_feature, err_feature])
                .reset_index()
        )

        # Add error bands for each group
        for index, group in enumerate(thedata[group_feature].unique()):
            group_data = thedata[thedata[group_feature] == group]
            color = hex_palette[index]

            # Convert hex to rgba for transparency
            if color.startswith('#'):
                r = int(color[1:3], 16)
                g = int(color[3:5], 16)
                b = int(color[5:7], 16)
                rgba_color = f'rgba({r}, {g}, {b}, {alpha})'
            else:
                rgba_color = color

            if err_style == 'band':
                group_data_clean = group_data.dropna(subset=[summary_feature, err_feature])  # make sure we do not plot nans, which mangle up errorbands.
                # Add shaded error band
                afigure.add_trace(go.Scatter(
                    x=list(group_data_clean[x_feature]) + list(group_data_clean[x_feature][::-1]),
                    y=list(group_data_clean[summary_feature] + group_data_clean[err_feature]) + list((group_data_clean[summary_feature] - group_data_clean[err_feature])[::-1]),
                    fill='toself',
                    fillcolor=rgba_color,
                    line=dict(color='rgba(255,255,255,0)'),
                    showlegend=False,
                    hoverinfo='skip',
                    name=group
                ))
            elif err_style == 'bars':
                afigure.add_trace(go.Scatter(
                    x=list(group_data[x_feature]),
                    y=list(group_data[summary_feature]),
                    error_y=dict(
                        type='data',  # value of error bar given in data coordinates
                        array=group_data[err_feature],
                        color=rgba_color,
                        visible=True),
                    showlegend=False,
                    hoverinfo='skip',
                    name=group
                ))

        # Add lines for each group (so that they are on top of the error bands).
        for index, group in enumerate(thedata[group_feature].unique()):
            group_data = thedata[thedata[group_feature] == group]
            color = hex_palette[index]

            # Add the line on top
            afigure.add_trace(go.Scatter(
                x=group_data[x_feature],
                y=group_data[summary_feature],
                name=group,
                mode='lines',
                line=dict(color=color, width=3),
                customdata=group_data[[err_feature]],
                hovertemplate=f'<b>%{{fullData.name}}</b><br>{x_feature}: %{{x}}<br>{summary_feature}: %{{y:.3f}}<br>sem: %{{customdata[0]:.3f}}<extra></extra>'
            ))

        afigure._plot_type = 'line'  # custom property to distinguish between line and box plots.

        return afigure

    @classmethod
    def plotly_boxplot(cls, df: pd.DataFrame, x_feature: str = 'experimental group',
                       y_feature: str = None, hex_palette=px.colors.qualitative.D3,
                       jitter_range: tuple[float, float] = (-.1, .1),
                       plot_style: str = 'box') -> go.Figure:
        """
        Generates a box/scatter plot using plotly. Boxes, violins or mean+/-error represent summary statistics,
        and a scatter plot displays individual observations.

        :param df: pandas DataFrame containing the data to be plotted.
        :param x_feature: string containing the name of the data frame column to be plotted on the X axis
            (e.g. a group name, 'water', 'control', 'treated').
        :param y_feature: string containing the name of the data frame column to be plotted on the Y axis
            (e.g. a certain measurement, 'area', 'perimeter', etc.).
        :param hex_palette: color palette to use to display each of the groups.
        :param jitter_range: tuple containing two floats indicating how far from the centre can dots
            representing individual observations deviate (negative values indicate deviations to the left,
            positive values to the right).
        :param plot_style: one of 'box', 'violin' or 'strip'.
        :return: plotly figure
        """
        thedata = df.groupby([x_feature, 'experiment index'], as_index=False, sort=False).first()

        afigure: go.Figure = go.Figure()
        groups = thedata[x_feature].unique()

        for ind, _group in enumerate(groups):
            _group_data = thedata[thedata[x_feature] == _group]

            match plot_style:
                case 'box':
                    afigure.add_trace(go.Box(
                        x=[ind] * len(_group_data),
                        y=_group_data[y_feature],
                        name=_group,
                        marker=dict(
                            color=hex_palette[ind],
                            line=dict(
                                color='black',
                                width=1.5
                            )
                        ),
                        line=dict(
                            color='black',
                            width=1.5
                        ),
                        fillcolor=hex_palette[ind],
                        boxpoints=False,  # we add points manually below
                        showlegend=False,
                    ))

                case 'violin':
                    afigure.add_trace(go.Violin(
                        x=[ind] * len(_group_data),
                        y=_group_data[y_feature],
                        name=_group,
                        marker=dict(
                            color=hex_palette[ind],
                            line=dict(
                                color='black',
                                width=1.5
                            )
                        ),
                        line=dict(
                            color='black',
                            width=1.5
                        ),
                        fillcolor=hex_palette[ind],
                        box_visible=True,
                        points=False,  # we add points manually below
                        showlegend=False,
                    ))

                case 'strip':
                    vals = _group_data[y_feature]
                    mean_val = numpy.mean(vals)
                    sd_val = numpy.std(vals, ddof=1)

                    # Mean bar
                    afigure.add_trace(go.Scatter(
                        x=[ind],
                        y=[mean_val],
                        mode="markers",
                        marker=dict(symbol="line-ew",
                                    size=30,
                                    line=dict(color='black',
                                              width=4,
                                              )
                                    ),
                        error_y=dict(
                            type="constant",
                            value=sd_val,
                            visible=True,
                            color='black',  # colors[group],
                            thickness=2,
                            width=8,  # cap width
                        ),
                        showlegend=False,
                        name=_group,
                    ))

                case _:
                    return afigure

        # Add strip plot points
        for ind, _group in enumerate(groups):
            _group_data = thedata[thedata[x_feature] == _group]
            x_jitter = numpy.random.uniform(jitter_range[0], jitter_range[1], len(_group_data))

            point_color = 'black' if plot_style in {'box', 'violin'} else hex_palette[ind]  # using set {} instead of list [] for optimal speed.

            afigure.add_trace(go.Scatter(
                x=[ind] * len(_group_data) + x_jitter,
                y=_group_data[y_feature],
                mode='markers',
                marker=dict(color=point_color, size=6, opacity=0.75),
                showlegend=False,
                customdata=_group_data[['file name', 'experiment index', 'experimental group']],  # add column(s) you want
                hovertemplate='<b>group:</b> %{customdata[2]}<br>' +
                              '<b>' + y_feature + ':</b> %{y}<br>' +
                              '<b>file name:</b> %{customdata[0]}<br>' +
                              '<b>index:</b> %{customdata[1]}<br><extra></extra>'
            ))

        afigure.update_layout(
            template="simple_white",
            width=500,
            xaxis=dict(
                tickvals=list(range(len(groups))),
                ticktext=list(groups),
            ),
        )

        afigure._plot_type = 'box'  # custom property to distinguish between line and box plots.

        return afigure

    @classmethod
    def plotly_format_figure(cls, afigure, x_range: tuple = (None, None), y_range: tuple = (None, None), x_label: str = '', y_label: str = '', layout_kwargs: dict | None = None, trace_kwargs: dict | None = None):
        """
        Format a plotly figure for display on notebooks.

        :param afigure: plotly figure to be formatted. See plotly_lineplot_witherrors and plotly_boxplot for functions
            to generate plotly figures.
        :param x_range: tuple containing two floats that determine the range of the X axis. Defaults to
            (None, None) for autoscaling.
        :param y_range: tuple containing two floats that determine the range of the Y axis. Defaults to
            (None, None) for autoscaling.
        :param x_label: string containing the X axis label.
        :param y_label: string containing the Y axis label.
        :param layout_kwargs: optional dict of keyword args passed to figure.update_layout(), overriding
            the default style. Note: top-level keys replace defaults entirely (no deep merge).
        :param trace_kwargs: optional dict of keyword args passed to figure.update_traces().

        :return: N/A.
        """

        layout_kwargs = layout_kwargs or {}
        trace_kwargs = trace_kwargs or {}

        if hasattr(afigure, "_plot_type") and afigure._plot_type == 'box':
            n_groups: int = len(afigure.data) / 2
            x_range = (-.5, n_groups - .5)

        # Automated x-limit detection for line plots.
        if (not hasattr(afigure, '_plot_type') or (hasattr(afigure, '_plot_type') and afigure._plot_type == 'line')) and (x_range[0] is None or x_range[1] is None):
            all_x_values = []
            for trace in afigure.data:
                if trace.x is not None:
                    all_x_values.extend([x for x, y in zip(trace.x, trace.y) if pd.notna(x) and pd.notna(y)])
            if all_x_values:
                x_min = min(all_x_values) if x_range[0] is None else x_range[0]
                x_max = max(all_x_values) if x_range[1] is None else x_range[1]
                x_range = (x_min, x_max)

        default_layout = dict(
            template='plotly_white',  # clean white background
            font=dict(
                family='Arial, sans-serif',
                size=24,
                color='#333',
            ),
            legend=dict(
                title='',
                borderwidth=0,  # Remove border (instead of frameon=False)
                x=1.02,
                y=1,
                font=dict(size=18),
            ),
            xaxis=dict(
                title=x_label,
                showline=True,
                linewidth=2,
                linecolor='black',
                mirror=False,
                range=x_range,
                showgrid=False,
                ticks="inside",
                zeroline=False,
            ),
            yaxis=dict(
                title=cls.wrap_label(y_label),
                showline=True,
                linewidth=2,
                linecolor='black',
                mirror=False,
                range=y_range,
                showgrid=False,
                ticks="inside",
                zeroline=False,
            ),
            autosize=True,  # automatically expand and contract to the available container width.
            plot_bgcolor='white',
            width=None,
            # margin=dict(l=100, r=100, t=60, b=100)
        )

        afigure.update_layout(**default_layout)
        afigure.update_layout(**layout_kwargs)
        afigure.update_traces(**trace_kwargs)

    @classmethod
    def plotly_trajectories(cls, coordinates: list, xy_res: float = 1.0, t_res: float = 1.0,
                            colour_by: str = "trajectory", thecolormap: str = "Viridis", figure: go.Figure = None) -> go.Figure | None:
        """
            Plot coordinate trajectories over time.

            Parameters
            ----------
            coordinates : list
                per-frame and point list of  coordinates. Expected shape is roughly:
                coordinates[frame][y, x]
            xy_res : float
                pixel size.
            t_res : float
                time step between frames (seconds per frame).
            colour_by : str
                "trajectory" for one color per fiducial trajectory (default behavior),
                "time" for one color per time point shared across all trajectories.
            thecolormap : str
                plotly colormap to use for time-based colouring.
            figure : go.Figure | None
                existing figure to append traces to, or None to create a new one.
        """

        if not coordinates:
            return None

        if not figure:
            figure = go.Figure()

        first: int = -1
        last: int = -1

        for index, apoint in enumerate(coordinates):
            if apoint:
                first = index
                break

        for index, apoint in enumerate(coordinates[-1:0:-1]):
            if apoint:
                last = len(coordinates) - index
                break

        if first < 0 or last < 0:
            return None

        n_coordinates = len(coordinates[first])
        n_frames = last - first
        if n_coordinates == 0 or n_frames <= 0:
            return None

        point_coords = numpy.asarray([[coordinates[z][ind_coord][:] for ind_coord in range(n_coordinates)] for z in range(first, last)], dtype=float)

        # Normalize each trajectory so final point is at the origin; then apply spatial scaling.
        point_coords[:, :, 0] -= point_coords[-1, :, 0]
        point_coords[:, :, 1] -= point_coords[-1, :, 1]
        point_coords *= xy_res
        thetimes = numpy.arange(point_coords.shape[0]) * t_res

        match colour_by:
            # one colour per trajectory
            case "trajectory":
                for ind_coord in range(n_coordinates):
                    figure.add_trace(
                        go.Scatter(
                            x=point_coords[:, ind_coord, 0],
                            y=point_coords[:, ind_coord, 1],
                            mode="lines+markers",
                            name="",
                            customdata=thetimes,
                            hovertemplate=f"t=%{{customdata}}s <b>{ind_coord + 1}</b>",
                        )
                    )

            # one colour per time point
            case "time":
                # first, draw each trajectory as a gray line.
                for ind_coord in range(n_coordinates):
                    figure.add_trace(
                        go.Scatter(
                            x=point_coords[:, ind_coord, 0],
                            y=point_coords[:, ind_coord, 1],
                            mode="lines",
                            line=dict(color="lightgray", width=1),
                            name=f"<b>{str(ind_coord + 1)}</b>",
                            showlegend=False,
                            hoverinfo="skip",
                        )
                    )

                x_flat = point_coords[:, :, 0].reshape(-1)
                y_flat = point_coords[:, :, 1].reshape(-1)
                t_flat = numpy.repeat(thetimes, n_coordinates)
                traj_id_flat = numpy.tile(numpy.arange(1, n_coordinates + 1), point_coords.shape[0])

                figure.add_trace(
                    go.Scatter(
                        x=x_flat,
                        y=y_flat,
                        mode="markers",
                        name="",
                        customdata=numpy.column_stack((t_flat, traj_id_flat)),
                        hovertemplate=("t=%{customdata[0]}s <b>%{customdata[1]}</b>"),
                        marker=dict(
                            size=7,
                            color=t_flat,
                            colorscale=thecolormap,
                            cmin=float(thetimes.min()) if thetimes.size else 0.0,
                            cmax=float(thetimes.max()) if thetimes.size else 1.0,
                            showscale=True,
                            colorbar=dict(title="time (s)"),
                            line=dict(width=0),
                        ),
                        showlegend=False,
                    )
                )

            case _:
                raise ValueError(f"Invalid colour_by value: {colour_by}. Must be 'trajectory' or 'time'.")

        RUtils.plotly_format_figure(figure, x_label="X (\u03BCm)", y_label="Y (\u03BCm)", layout_kwargs=dict(
            yaxis=dict(range=None, autorange="reversed", scaleanchor='x', scaleratio=1)))

        return figure

    @classmethod
    def wrap_label(cls, label, chars_per_line=20):
        words = label.split()
        lines = []
        current_line = []
        for word in words:
            if sum(len(w) for w in current_line) + len(word) > chars_per_line:
                lines.append(' '.join(current_line))
                current_line = [word]
            else:
                current_line.append(word)
        lines.append(' '.join(current_line))
        return '<br>'.join(lines)


class SizedStack(object):

    def __init__(self, max_length: int):
        self.max_length: int = max_length
        self.ls = []

    def push(self, st: object):
        if len(self.ls) == self.max_length:
            self.ls.pop(0)

        self.ls.append(st)

    def get_list(self):
        return self.ls

    def pop(self):
        if len(self.ls) > 0:
            return self.ls.pop()
        else:
            return None
    
    def clear(self):
        self.ls.clear()

    def __repr__(self) -> str:
        return self.ls.__repr__()
