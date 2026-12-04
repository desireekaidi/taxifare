#FastAPI Instance
"""TaxiFare API — final API after iterations."""
import pandas as pd
from fastapi import FastAPI

from taxifare.predict import MODEL_PATH, load_model, predict

# FastAPI instance
app = FastAPI()

# Load the trained pipeline once, when the API starts
app.state.model = load_model(MODEL_PATH)


# Root endpoint
@app.get("/")
def root():
    """Confirm that the API is running."""
    return {"greeting": "Hello, welcome to the TaxiFare API"}


# Dummy endpoint
@app.get("/dummy")
def dummy():
    """Dummy endpoint used to check that the API responds."""
    return {"status": "ok"}


# Prediction endpoint
@app.get("/predict")
def predict_fare(
    pickup_datetime: str,
    pickup_longitude: float,
    pickup_latitude: float,
    dropoff_longitude: float,
    dropoff_latitude: float,
    passenger_count: int,
):
    """Predict the taxi fare (in USD) for one ride."""
    X = pd.DataFrame([{
        "pickup_datetime": pickup_datetime,
        "pickup_longitude": pickup_longitude,
        "pickup_latitude": pickup_latitude,
        "dropoff_longitude": dropoff_longitude,
        "dropoff_latitude": dropoff_latitude,
        "passenger_count": passenger_count,
    }])

    y_pred = predict(app.state.model, X)

    return {"fare": float(y_pred[0])}
