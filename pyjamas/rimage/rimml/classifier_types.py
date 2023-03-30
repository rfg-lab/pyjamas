from strenum import StrEnum


class ClassifierTypes(StrEnum):
    # Classifier types.
    Unknown = "Unknown"
    SupportVectorMachine = "SVM"
    LogisticRegression = "LR"
    UNet = "U-Net"
    ReSCUNet = "ReSCU-Net"
