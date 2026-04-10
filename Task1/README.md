# Housing Price Prediction API

A FastAPI regression API using scikit-learn to predict housing prices from the provided dataset.

## Endpoints
- `POST /predict` - single and batch predictions
- `GET /model-info` - coefficients, intercept, and metrics
- `GET /health` - health check
- `GET /docs` - Swagger UI

## Local setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app/train.py
uvicorn app.main:app --reload
```

## Docker
```bash
docker build -t housing-price-api .
docker run -p 8000:8000 housing-price-api
```

Then open `http://localhost:8000/docs`.

## Sample payload
```json
{
  "inputs": [
    {
      "square_footage": 1550,
      "bedrooms": 3,
      "bathrooms": 2,
      "year_built": 1997,
      "lot_size": 6800,
      "distance_to_city_center": 4.1,
      "school_rating": 7.6
    },
    {
      "square_footage": 2200,
      "bedrooms": 4,
      "bathrooms": 2.5,
      "year_built": 2008,
      "lot_size": 9600,
      "distance_to_city_center": 7.0,
      "school_rating": 8.8
    }
  ]
}
```
