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

from typing import Callable, List

from pyjamas.rimage.rimclassifier.rimclassifier import rimclassifier
import pyjamas.rimage.rimclassifier.nn.cnn as cnn


class LeNet(rimclassifier):
    MINIBATCH_SIZE: int = 16  # only used by 'adam' or 'sgd' solvers.
    CONV_FILTER_SIZE: List[int] = [5, 5]
    CONV_FILTER_NUMBER: List[int] = [20, 50]
    ACTIVATION_FN: Callable = cnn.tanh
    POOL_SIZE: List[int] = [2, 2]
    FULLY_CONNECTED_NEURON_NUMBER: int = 500
    OUTPUT_CLASSES: int = 2
    MINI_BATCH_SIZE: int = 16
    EPOCHS: int = 60
    LEARNING_RATE: float = 0.001
    GPU: bool = False

    def __init__(self, parameters: dict = None):
        super().__init__(parameters)

        mini_batch_size: int = parameters.get('mini_batch_size', LeNet.MINI_BATCH_SIZE)
        epochs: int = parameters.get('epochs', LeNet.EPOCHS)
        learning_rate: float = parameters.get('learning_rate', LeNet.LEARNING_RATE)

        # These parameters have standard values for LeNet and do not need to be modified.
        # This code is here in case in the future we want to allow changes.
        conv_filter_size: List[int] = parameters.get('conv_filter_size', LeNet.CONV_FILTER_SIZE)
        conv_filter_number: List[int] = parameters.get('conv_filter_number', LeNet.CONV_FILTER_NUMBER)
        activation_fn: Callable = parameters.get('activation_fn', LeNet.ACTIVATION_FN)
        pool_size: List[int] = parameters.get('pool_size', LeNet.POOL_SIZE)
        fully_connected_neuron_number = parameters.get('fully_connected_neuron_number', LeNet.FULLY_CONNECTED_NEURON_NUMBER)
        output_classes: int = parameters.get('output_classes', LeNet.OUTPUT_CLASSES)
        gpu: bool = parameters.get('GPU', LeNet.GPU)

        conv_layer_2_size: List[int] = [(self.train_image_size[0]-conv_filter_size[0]+1)//pool_size[0],
                                        (self.train_image_size[1]-conv_filter_size[1]+1)//pool_size[1]]

        fully_connected_size: List[int] = [(conv_layer_2_size[0]-conv_filter_size[0]+1)//pool_size[0],
                                           (conv_layer_2_size[1]-conv_filter_size[1]+1)//pool_size[1]]

        self.classifier = parameters.get('classifier', cnn.Network([
            cnn.ConvPoolLayer(image_shape=(mini_batch_size, 1, self.train_image_size[0], self.train_image_size[1]),
                              filter_shape=(conv_filter_number[0], 1, conv_filter_size[0], conv_filter_size[1]),
                              poolsize=(pool_size[0], pool_size[1]),
                              activation_fn=activation_fn),
            cnn.ConvPoolLayer(image_shape=(mini_batch_size, conv_filter_number[0], conv_layer_2_size[0], conv_layer_2_size[1]),
                              filter_shape=(conv_filter_number[1], conv_filter_number[0], conv_filter_size[0], conv_filter_size[1]),
                              poolsize=(pool_size[0], pool_size[1]),
                              activation_fn=activation_fn),
            cnn.FullyConnectedLayer(n_in=conv_filter_number[1] * fully_connected_size[0] * fully_connected_size[1], n_out=fully_connected_neuron_number, activation_fn=activation_fn),
            cnn.SoftmaxLayer(n_in=fully_connected_neuron_number, n_out=output_classes)],
            epochs, mini_batch_size, learning_rate, gpu))
