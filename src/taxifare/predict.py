"""
This module loads a trained TaxiFare pipeline and makes predictions on new data.
"""

# Import necessary libraries
import joblib
import pandas as pd
from sklearn import set_config

# Make scikit-learn transformers return pandas DataFrames
# (the notebook trained the pipeline with this setting)
set_config(transform_output="pandas")


MODEL_PATH = "models/linreg_pipeline.joblib"


def load_model(model_path: str):
    """
    Load a trained pipeline from disk.

    Args:
        model_path: Path to the saved .joblib file.

    Returns:
        The loaded scikit-learn pipeline (preprocessing + model).
    """
    return joblib.load(model_path)


def predict(model, data: pd.DataFrame):
    """
    Predict taxi fares for new rides.

    Args:
        model: The loaded pipeline returned by load_model().
        data: A DataFrame with the columns pickup_datetime, pickup_longitude,
            pickup_latitude, dropoff_longitude, dropoff_latitude, passenger_count.

    Returns:
        A numpy array with one predicted fare (in USD) per row of data.
    """
    return model.predict(data)


if __name__ == "__main__":
    X_dummy = pd.DataFrame([{
        'pickup_datetime': '2013-07-06 17:18:00 UTC',
        'pickup_longitude': -73.950655,
        'pickup_latitude': 40.783282,
        'dropoff_longitude': -73.984365,
        'dropoff_latitude': 40.769802,
        'passenger_count': 1
    }])

    model = load_model(MODEL_PATH)

    print(predict(model, X_dummy))
