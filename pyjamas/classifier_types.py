class classifier_types():
    # Classifier types.
    SupportVectorMachine: int = 0
    LogisticRegression: int = 1
    UNet: int = 2
    ReSCUNet: int = 4

    # Identities and names must be in the same order in these lists for easy access
    identities = [SupportVectorMachine, LogisticRegression, UNet, ReSCUNet]
    names = ["SVM", "LR", "U-Net", "ReSCU-Net"]

