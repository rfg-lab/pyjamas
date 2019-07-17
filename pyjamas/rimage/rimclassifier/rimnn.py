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

from pyjamas.rimage.rimclassifier.rimclassifier import rimclassifier
from pyjamas.rml.rneuralnetmlp import RNeuralNetMLP
from pyjamas.rutils import RUtils


class nnmlp(rimclassifier):

    N_HIDDEN: int = 30
    L2: float = 0.
    EPOCHS: int = 100
    ETA: float = 0.001
    SHUFFLE: bool = True
    MINIBATCH_SIZE: int = 50
    SEED: int = 1

    # Should featurecalculator be a class attribute?
    def __init__(self, parameters: dict = None):
        super().__init__(parameters)

        # Not stored as object properties, as they are object properties for the classifier.
        #todo: use the same iea in rimlr and rimsvm? Are those values accessible from the classifier objects
        # in scikit image?
        n_hidden = parameters.get('n_hidden', nnmlp.N_HIDDEN)
        l2: float = parameters.get('l2', nnmlp.L2)
        epochs: int = parameters.get('epochs', nnmlp.EPOCHS)
        eta: float = parameters.get('eta', nnmlp.ETA)
        shuffle: bool = parameters.get('shuffle', nnmlp.SHUFFLE)
        minibatch_size: int = parameters.get('minibatch_size', nnmlp.MINIBATCH_SIZE)
        seed: int = parameters.get('seed', nnmlp.SEED)

        # Neural network/multilayer perceptron-specific parameters.
        self.classifier = parameters.get('classifier', RNeuralNetMLP(n_hidden, l2, epochs, eta, shuffle, minibatch_size,
                                                                     seed))

    def save_classifier(self, filename: str) -> bool:
        theclassifier = {
            'positive_training_folder': self.positive_training_folder,
            'negative_training_folder': self.negative_training_folder,
            'hard_negative_training_folder': self.hard_negative_training_folder,
            'train_image_size': self.train_image_size,
            'fc': self.fc,
            'step_sz': self.step_sz,
            'C': self.misclass_penalty_C,
            'iou_threshold': self.iou_threshold,
            'prob_threshold': self.prob_threshold,
            'max_num_objects_dial': self.max_num_objects,
            'classifier': self.classifier,
            'features_positive_array': self.features_positive_array,
            'features_negative_array': self.features_negative_array,
        }

        return RUtils.pickle_this(theclassifier, RUtils.set_extension(filename, rimclassifier.CLASSIFIER_EXTENSION))
