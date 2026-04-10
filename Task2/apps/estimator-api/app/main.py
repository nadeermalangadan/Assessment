import os
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import httpx
MODEL_API_URL = os.getenv("MODEL_API_URL", "http://localhost:8000")
app = FastAPI(title="Estimator API", version="1.0.0")
history = []
class HouseFeatures(BaseModel):
    square_footage: float
    bedrooms: float
    bathrooms: float
    year_built: int
    lot_size: float
    distance_to_city_center: float
    school_rating: float
class PredictionRequest(BaseModel):
    inputs: List[HouseFeatures]
@app.get("/api/health")
def health(): return {"status":"ok"}
@app.get("/api/estimates/history")
def get_history(): return {"history": history}
@app.post("/api/estimates")
async def create_estimate(payload: PredictionRequest):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{MODEL_API_URL}/predict", json=payload.model_dump())
        data = resp.json()
    history.append(data)
    return data
@app.post("/api/estimates/compare")
async def compare_estimates(payload: PredictionRequest):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{MODEL_API_URL}/predict", json=payload.model_dump())
        return resp.json()
