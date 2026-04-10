import pandas as pd
from fastapi import FastAPI
from app.model import FEATURES, load_metadata, load_model
from app.schemas import PredictionRequest, PredictionResponse, PredictionResponseItem

app = FastAPI(
    title="Housing Price Prediction API",
    version="1.0.0",
    description="FastAPI service for predicting housing prices using a scikit-learn regression model."
)

model = load_model()
metadata = load_metadata()

@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": True}

@app.get("/model-info")
def model_info():
    return metadata

@app.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest):
    df = pd.DataFrame([item.model_dump() for item in payload.inputs])
    preds = model.predict(df[FEATURES])
    return PredictionResponse(
        predictions=[
            PredictionResponseItem(index=i, predicted_price=round(float(pred), 2))
            for i, pred in enumerate(preds)
        ],
        model_version=metadata["model_version"],
    )
