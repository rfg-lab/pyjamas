from enum import Enum


class ClassifierTypes(Enum):
    # Classifier types.
    Unknown = "Unknown"
    SupportVectorMachine = "SVM"
    LogisticRegression = "LR"
    UNet = "U-Net"
    ReSCUNet = "ReSCU-Net"
