"""
A class to do image operations with cython optimizations.

The image is stored as a numpy array (image_array).

Because numpy arrays are accessed by row and col, all methods implemented here will use the row, col convention even to
represent points.

To cythonize this module: python setup.py build_ext --inplace

Followed by:

(at home): gcc -bundle -undefined dynamic_lookup -L/Users/rodrigo/anaconda/lib -arch x86_64 build/temp.macosx-10.7-x86_64-3.6/rimcore.o -L/Users/rodrigo/anaconda/lib -o /Users/rodrigo/src/pyjamas_package/rimage_c/rimcore.cpython-36m-darwin.so
(at work): gcc -bundle -undefined dynamic_lookup -L/anaconda3/lib -L/anaconda3/lib -arch x86_64 build/temp.macosx-10.9-x86_64-3.6/rimcore_c.o -L/anaconda3/lib -o /Users/rodrigo/src/pyjamas_package/rimage/rimcore_c.cpython-36m-darwin.so

"""

import numpy as np
cimport numpy as np
from scipy.sparse.csgraph import csgraph_from_dense, dijkstra

cdef inline int int_max(int a, int b): return a if a>=b else b
cdef inline int int_min(int a, int b): return a if a<=b else b


# SHOULD THIS BE CALLED RImageOps and all methods be static (similar to PIL.ImageOps)
class RImage:
    image_array = []  # type: np.array

    def __init__(self, image_in):
        self.image_array = image_in

    # Return a tuple with all the points between thesrc and thedst. thesrc and thedst are in (col=x, row=y) format
    def livewire(self, thesrc, thedst, margin):
        # Copy parameters. This is critical. I had a headache, because the function was modifying the parameter values.
        src = thesrc.copy()
        dst = thedst.copy()

        # Crop image. Note that image_array.shape returns size in (rows, columns) format. But src and dst are in (col=x, row=y) format.
        minx = int_max(0, int_min(src[0], dst[0]) - margin)
        maxx = int_min(self.image_array.shape[1] - 1, int_max(src[0], dst[0]) + margin) + 1
        miny = int_max(0, int_min(src[1], dst[1]) - margin)
        maxy = int_min(self.image_array.shape[0] - 1, int_max(src[1], dst[1]) + margin) + 1

        # Crop image.
        if self.image_array.ndim == 3:
            im = self.image_array[miny:maxy, minx:maxx, 0].copy()
        else:
            im = self.image_array[miny:maxy, minx:maxx].copy()

        # Adjust source and destination coordinates.
        src[0] -= minx
        src[1] -= miny
        dst[0] -= minx
        dst[1] -= miny

        src_ind, dst_ind = self.sub2ind(np.asarray(im.shape, dtype=np.int32), np.asarray([src[1], dst[1]], dtype=np.int32), np.asarray([src[0], dst[0]], dtype=np.int32))

        # Make sure the cropped image is a matrix and invert it so that high intensities become low ones, and we can
        # search for the minimal cost path.
        im[:] = np.max(im) - im[:]  # This modifies the array in place, which avoids having to reallocate the memory
        # (which is slow).
        # Doing im = np.max(im) - im produces the same result, but reallocates the memory.

        # Create graph.
        matrix_sparse, _ = self.makeGraph(im)

        distances, predecessors = dijkstra(matrix_sparse, directed=True, indices=src_ind, return_predecessors=True)

        path = []

        i = dst_ind
        while i != src_ind:
            path.append(i)
            i = predecessors[i]

        path.append(src_ind)
        path = path[::-1]

        path = self.ind2sub(im.shape, np.asarray(path))

        # Generate coordinates.
        return [[x+minx, y+miny] for x, y in zip(path[:][1], path[:][0])]

    """
    def makeGraph(self, im):
        rows = np.arange(im.shape[0])
        cols = np.arange(im.shape[1])
        therows, thecols = np.meshgrid(rows, cols)

        therows = np.reshape(therows, therows.size)
        thecols = np.reshape(thecols, thecols.size)

        all_pixels = np.array([(arow, acol) for arow, acol in zip(therows, thecols)])

        # Find one index per pixel.
        all_pixels_ind = self.sub2ind(im.shape, all_pixels[:, 0], all_pixels[:, 1])

        # Declaration of the matrix that contains pairs of neighbouring nodes and the cost associated with that edge.
        weight_matrix = np.ones((all_pixels_ind.size, all_pixels_ind.size)) * np.inf

        # Now build the matrix.
        # For each pixel.
        for i, coords in enumerate(all_pixels):
            # Calculate the neighbours and find their pixel ids and coordinates.
            theneighbours = self._N8_(coords[0], coords[1], im.shape)
            theneighbours_ind = self.sub2ind(im.shape, theneighbours[:, 0], theneighbours[:, 1])  # Convert all vertices once and use dictionary?
            isrc = self.sub2ind(im.shape, np.array([coords[0]]), np.array([coords[1]]))
            # For each neighbour ...
            for j, idst in enumerate(theneighbours_ind):
                weight_matrix[isrc, idst] = im[theneighbours[j,0], theneighbours[j,1]]

        # And use the matrix to build the graph.
        graph_sparse = csgraph_from_dense(weight_matrix, null_value=np.inf)

        return graph_sparse, weight_matrix
    """

    @staticmethod
    def makeGraph(im):
        cdef unsigned int i, j, idst

        cdef np.ndarray rows = np.arange(im.shape[0])
        cdef np.ndarray cols = np.arange(im.shape[1])

        cdef np.ndarray all_pixels = np.zeros([im.shape[0]*im.shape[1], 2], dtype=np.int32)
        cdef np.ndarray all_pixels_ind = np.zeros([im.shape[0]*im.shape[1], 1], dtype=np.int32)

        # Declaration of the matrix that contains pairs of neighbouring nodes and the cost associated with that edge.
        cdef np.ndarray weight_matrix = np.ones((all_pixels_ind.size, all_pixels_ind.size)) * np.inf

        cdef np.ndarray therows, thecols

        therows, thecols = np.meshgrid(rows, cols)

        therows = np.reshape(therows, therows.size)
        thecols = np.reshape(thecols, thecols.size)

        for i in rows:
            for j in cols:
                idst = i*im.shape[1] + j
                all_pixels[idst, 0] = i
                all_pixels[idst, 1] = j
                all_pixels_ind[idst] = idst

        # Now build the matrix.
        # For each pixel.
        for i in range(all_pixels_ind.shape[0]):
            coords = all_pixels[i] # This is equivalent to all_pixels[i, 0:2] (remember the last index is not included)

            # Calculate the neighbours and find their pixel ids and coordinates.
            theneighbours = RImage._N8_(coords[0], coords[1], im.shape)

            theneighbours_ind = RImage.sub2ind(np.asarray(im.shape, dtype=np.int32), theneighbours[:, 0], theneighbours[:, 1])  # Convert all vertices once and use dictionary?

            isrc = RImage.sub2ind(np.asarray(im.shape, dtype=np.int32), np.asarray([coords[0]], dtype=np.int32), np.asarray([coords[1]], dtype=np.int32))

            # For each neighbour ...
            for j in range(len(theneighbours_ind)):
                print(j)
                print(theneighbours_ind[j])
                print(all_pixels_ind.size)
                print(im.shape)
                print(theneighbours[j, 0], theneighbours[j,1])
                print('------------------')
                idst = theneighbours_ind[j]
                weight_matrix[isrc, idst] = im[theneighbours[j,0], theneighbours[j,1]]

        # And use the matrix to build the graph.
        graph_sparse = csgraph_from_dense(weight_matrix, null_value=np.inf)

        return graph_sparse, weight_matrix

    # 4 neighbours (removing pixels outside the image).
    @staticmethod
    def _N4_(row, col, imsize=(np.inf, np.inf)):
        initial = np.asarray([[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1]], dtype=np.int32)
        big_enough = np.intersect1d((initial[:, 0] >= 0).nonzero(), (initial[:, 1] >= 0).nonzero())
        small_enough = np.intersect1d((initial[:, 0] < imsize[0]).nonzero(), (initial[:, 1] < imsize[1]).nonzero())
        good_rows = np.intersect1d(big_enough, small_enough)

        final = initial[good_rows, :]

        return final

    # Diagonal neighbours (removing pixels outside the image).
    @staticmethod
    def _ND_(row, col, imsize=(np.inf, np.inf)):
        initial = np.asarray([[row - 1, col - 1], [row + 1, col - 1], [row + 1, col + 1], [row - 1, col + 1]], dtype=np.int32)
        big_enough = np.intersect1d((initial[:, 0] >= 0).nonzero(), (initial[:, 1] >= 0).nonzero())
        small_enough = np.intersect1d((initial[:, 0] < imsize[0]).nonzero(), (initial[:, 1] < imsize[1]).nonzero())
        good_rows = np.intersect1d(big_enough, small_enough)

        final = initial[good_rows, :]

        return final

    # 8 neighbours (removing pixels outside the image)
    @staticmethod
    def _N8_(row, col, imsize=(np.inf, np.inf)):
        return np.vstack((RImage._N4_(row, col, imsize), RImage._ND_(row, col, imsize)))


    # array_shape takes on the format [rows, cols].
    @staticmethod
    def sub2ind(int[:] array_shape, int[:] rows, int[:] cols):
        cdef:
            int[:] ind = rows
            int array_sz = np.prod(array_shape)
            int i

        for i in range(len(rows)):
            ind[i] = rows[i] * array_shape[1] + cols[i]
            if ind[i] < 0 or ind[i] > array_sz:
                ind[i] = -1

        return ind

    @staticmethod
    def ind2sub(array_shape, ind):
        bad_values = np.concatenate(((ind < 0).nonzero(), (ind >= np.prod(array_shape)).nonzero()))

        rows = np.asarray(ind.astype('int') / array_shape[1], dtype=np.int32)
        cols = ind % array_shape[1]

        if bad_values != []:
            rows[bad_values] = -1
            cols[bad_values] = -1

        return (rows, cols)

    def stretch(self, low=0, high=100, minimum=0, maximum=255):
        """
        Linear stretch of the contrast of an image.
        :param image_in: an image array
        :param low: lower percentile of the image to be mapped to the minimum value (0)
        :param high: higher percentile (100)
        :param minimum: minimum pixel value in the resulting image (0)
        :param maximum: maximum pixel value (255)
        :return: image_out, an image array.
        """

        if low > high:
            tmp = low
            low = high
            high = tmp

        # Define output variable.
        image_out = self.image_array

        # Find the appropriate pixel values for the low and high thresholds.
        if low == 0:
            low = np.min(self.image_array)
        else:
            low = np.percentile(self.image_array, low)

        if high == 100:
            high = np.max(self.image_array)
        else:
            high = np.percentile(self.image_array, high)

        # Determine the scaling factor.
        sc = (maximum - minimum) / (high - low)

        # Linear stretch of image_in.
        if low != 0:
            image_out = image_out - low

        if sc != 1:
            image_out = image_out * sc

        if minimum != 0:
            image_out = image_out + minimum

        return image_out

    @staticmethod
    def fib(n):
        cdef int i
        cdef double a = 0.0, b = 1.0

        for i in range(n):
            a, b = a + b, a

        return a


