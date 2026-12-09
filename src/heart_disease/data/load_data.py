from ucimlrepo import fetch_ucirepo


def load_data():
    """Download and load the UCI Heart Disease dataset."""

    heart_disease = fetch_ucirepo(id=45)

    X = heart_disease.data.features
    y = heart_disease.data.targets

    return X, y