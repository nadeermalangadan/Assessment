import json, os, pickle
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
FEATURES = ["square_footage","bedrooms","bathrooms","year_built","lot_size","distance_to_city_center","school_rating"]
TARGET = "price"
def train():
    df = pd.read_csv("../../data/House-Price-Dataset.csv")
    X = df[FEATURES]
    y = df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LinearRegression()
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    os.makedirs("artifacts", exist_ok=True)
    with open("artifacts/model.pkl", "wb") as f: pickle.dump(model, f)
    with open("artifacts/metadata.json", "w") as f:
        json.dump({"model_type":"LinearRegression","model_version":"1.0.0","features":FEATURES,"intercept":float(model.intercept_),"coefficients":{k: float(v) for k,v in zip(FEATURES, model.coef_)},"mae":float(mean_absolute_error(y_test,preds)),"rmse":float(np.sqrt(mean_squared_error(y_test,preds))),"r2":float(r2_score(y_test,preds))}, f, indent=2)
if __name__ == "__main__": train()
