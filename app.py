from fastapi import FastAPI

from src.schema import AdultRequest
from src.predict import predict_income

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Adult Income API"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(request: AdultRequest):

    prediction = predict_income(
        request.model_dump()
    )

    return {
        "prediction": prediction
    }