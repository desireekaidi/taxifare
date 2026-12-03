"""TaxiFare API — created skeleton with root endpoint and dummy endpoint."""

from fastapi import FastAPI

#FastAPI Instance
app = FastAPI()

# Root endpoint
@app.get("/")
def root():
    """Confirm that the API is running."""
    return {"greeting": "Hello, welcome to the TaxiFare API"}

#Dummy endpoint
@app.get("/dummy")
def dummy():
    """Dummy endpoint used to check that the API responds."""
    return {"status": "ok"}
