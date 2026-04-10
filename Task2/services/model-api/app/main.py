import json, pickle
import pandas as pd
from fastapi import FastAPI
from app.schemas import PredictionRequest
FEATURES = ["square_footage","bedrooms","bathrooms","year_built","lot_size","distance_to_city_center","school_rating"]
app = FastAPI(title="Housing Price Prediction API", version="1.0.0")
with open("artifacts/model.pkl", "rb") as f: model = pickle.load(f)
with open("artifacts/metadata.json", "r") as f: metadata = json.load(f)
@app.get("/health")
def health(): return {"status":"ok"}
@app.get("/model-info")
def model_info(): return metadata
@app.post("/predict")
def predict(payload: PredictionRequest):
    df = pd.DataFrame([item.model_dump() for item in payload.inputs])
    preds = model.predict(df[FEATURES])
    return {"predictions":[{"index":i,"predicted_price":round(float(v),2)} for i,v in enumerate(preds)],"model_version":metadata["model_version"]}
