"""
A class to do image operations.

The image is stored as a numpy array (image_array).

Because numpy arrays are accessed by row and col, all methods implemented here will use the row, col convention even to
represent points.
"""

import numpy
from scipy.sparse.csgraph import csgraph_from_dense, dijkstra


# SHOULD THIS BE CALLED RImageOps and all methods be static (similar to PIL.ImageOps)
class RImage:
    image_array = []  # type: numpy.array

    def __init__(self, image_in):
        self.image_array = image_in

    # Return a tuple with all the points between thesrc and thedst. thesrc and thedst are in (col=x, row=y) format
    def livewire(self, thesrc, thedst, margin):
        # Copy parameters. This is critical. I had a headache, because the function was modifying the parameter values.
        src = thesrc.copy()
        dst = thedst.copy()

        # Crop image. Note that image_array.shape returns size in (rows, columns) format. But src and dst are in (col=x, row=y) format.
        minx = max(0, min(src[0], dst[0]) - margin)
        maxx = min(self.image_array.shape[1] - 1, max(src[0], dst[0]) + margin) + 1
        miny = max(0, min(src[1], dst[1]) - margin)
        maxy = min(self.image_array.shape[0] - 1, max(src[1], dst[1]) + margin) + 1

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

        src_ind, dst_ind = self.sub2ind(im.shape, numpy.array([src[1], dst[1]]), numpy.array([src[0], dst[0]]))

        # Make sure the cropped image is a matrix and invert it so that high intensities become low ones, and we can
        # search for the minimal cost path.
        im[:] = numpy.max(im) - im[:]  # This modifies the array in place, which avoids having to reallocate the memory
        # (which is slow).
        # Doing im = numpy.max(im) - im produces the same result, but reallocates the memory.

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

        path = self.ind2sub(im.shape, numpy.array(path))

        # Generate coordinates.
        return [[x+minx, y+miny] for x, y in zip(path[:][1], path[:][0])]

    def makeGraph(self, im):
        rows = numpy.arange(im.shape[0])
        cols = numpy.arange(im.shape[1])
        therows, thecols = numpy.meshgrid(rows, cols)

        therows = numpy.reshape(therows, therows.size)
        thecols = numpy.reshape(thecols, thecols.size)

        all_pixels = numpy.array([(arow, acol) for arow, acol in zip(therows, thecols)])

        # Find one index per pixel.
        all_pixels_ind = self.sub2ind(im.shape, all_pixels[:, 0], all_pixels[:, 1])

        # Declaration of the matrix that contains pairs of neighbouring nodes and the cost associated with that edge.
        weight_matrix = numpy.ones((all_pixels_ind.size, all_pixels_ind.size)) * numpy.inf

        # Now build the matrix.
        # For each pixel.
        for i, coords in enumerate(all_pixels):
            # Calculate the neighbours and find their pixel ids and coordinates.
            theneighbours = self._N8_(coords[0], coords[1], im.shape)
            theneighbours_ind = self.sub2ind(im.shape, theneighbours[:, 0], theneighbours[:, 1])  # Convert all vertices once and use dictionary?
            isrc = self.sub2ind(im.shape, numpy.array([coords[0]]), numpy.array([coords[1]]))
            # For each neighbour ...
            for j, idst in enumerate(theneighbours_ind):
                weight_matrix[isrc, idst] = im[theneighbours[j,0], theneighbours[j,1]]

        # And use the matrix to build the graph.
        graph_sparse = csgraph_from_dense(weight_matrix, null_value=numpy.inf)

        return graph_sparse, weight_matrix

    # 4 neighbours (removing pixels outside the image).
    def _N4_(self, row, col, imsize=(numpy.inf, numpy.inf)):
        initial = numpy.array([[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1]], dtype=numpy.int16)
        big_enough = numpy.intersect1d((initial[:, 0] >= 0).nonzero(), (initial[:, 1] >= 0).nonzero())
        small_enough = numpy.intersect1d((initial[:, 0] < imsize[0]).nonzero(), (initial[:, 1] < imsize[1]).nonzero())
        good_rows = numpy.intersect1d(big_enough, small_enough)

        final = initial[good_rows, :]

        return final

    # Diagonal neighbours (removing pixels outside the image).
    def _ND_(self, row, col, imsize=(numpy.inf, numpy.inf)):
        initial = numpy.array([[row - 1, col - 1], [row + 1, col - 1], [row + 1, col + 1], [row - 1, col + 1]], dtype=numpy.int16)
        big_enough = numpy.intersect1d((initial[:, 0] >= 0).nonzero(), (initial[:, 1] >= 0).nonzero())
        small_enough = numpy.intersect1d((initial[:, 0] < imsize[0]).nonzero(), (initial[:, 1] < imsize[1]).nonzero())
        good_rows = numpy.intersect1d(big_enough, small_enough)

        final = initial[good_rows, :]

        return final

    # 8 neighbours (removing pixels outside the image)
    def _N8_(self, row, col, imsize=(numpy.inf, numpy.inf)):
        return numpy.vstack((self._N4_(row, col, imsize), self._ND_(row, col, imsize)))


    # array_shape takes on the format [rows, cols].
    def sub2ind(self, array_shape, rows, cols):
        ind = rows * array_shape[1] + cols

        if type(ind) == numpy.int:
            ind = numpy.array([ind])

        bad_values = numpy.concatenate(((ind < 0).nonzero(), (ind >= numpy.prod(array_shape)).nonzero()))

        ind[bad_values] = -1

        return ind

    def ind2sub(self, array_shape, ind):
        bad_values = numpy.concatenate(((ind < 0).nonzero(), (ind >= numpy.prod(array_shape)).nonzero()))

        rows = numpy.array(ind.astype('int') / array_shape[1], dtype=numpy.int)
        cols = ind % array_shape[1]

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

        image_out: numpy.array = []

        if low > high:
            tmp = low
            low = high
            high = tmp

        # Define output variable.
        image_out = self.image_array

        # Find the appropriate pixel values for the low and high thresholds.
        if low == 0:
            low = numpy.min(self.image_array)
        else:
            low = numpy.percentile(self.image_array, low)

        if high == 100:
            high = numpy.max(self.image_array)
        else:
            high = numpy.percentile(self.image_array, high)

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
