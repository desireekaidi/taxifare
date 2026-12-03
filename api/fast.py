"""TaxiFare API — created skeleton with root endpoint and dummy endpoint."""

from fastapi import FastAPI

#FastAPI Instance
app = FastAPI()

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

# Make prediction end point
@app.get("/predict")
def predict(
    pickup_datetime: str,
    pickup_longitude: float,
    pickup_latitude: float,
    dropoff_longitude: float,
    dropoff_latitude: float,
    passenger_count: int,
):
    """Return a placeholder fare until real model is in place."""
    fare = float(passenger_count * 2.5)
    return {"fare": fare}
