import json
import pickle
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = BASE_DIR / "artifacts"
MODEL_PATH = ARTIFACTS_DIR / "model.pkl"
METADATA_PATH = ARTIFACTS_DIR / "metadata.json"

FEATURES = [
    "square_footage",
    "bedrooms",
    "bathrooms",
    "year_built",
    "lot_size",
    "distance_to_city_center",
    "school_rating",
]


def load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


def load_metadata():
    with open(METADATA_PATH, "r") as f:
        return json.load(f)
