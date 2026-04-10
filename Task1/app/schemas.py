from pydantic import BaseModel, Field
from typing import List

class HouseFeatures(BaseModel):
    square_footage: float = Field(..., gt=0)
    bedrooms: float = Field(..., ge=0)
    bathrooms: float = Field(..., ge=0)
    year_built: int
    lot_size: float = Field(..., gt=0)
    distance_to_city_center: float = Field(..., ge=0)
    school_rating: float = Field(..., ge=0, le=10)

class PredictionRequest(BaseModel):
    inputs: List[HouseFeatures]

class PredictionResponseItem(BaseModel):
    index: int
    predicted_price: float

class PredictionResponse(BaseModel):
    predictions: List[PredictionResponseItem]
    model_version: str
