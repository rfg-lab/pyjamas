from enum import Enum


class classifier_types(Enum):
    # Classifier types.
    Unknown = "Unknown"
    SupportVectorMachine = "SVM"
    LogisticRegression = "LR"
    UNet = "U-Net"
    ReSCUNet = "ReSCU-Net"
