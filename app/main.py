from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import FileResponse
import joblib
import numpy as np
from app.schemas import HouseFeatures, PredictionResponse

ml_models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load model into memory on startup
    ml_models["house_price"] = joblib.load("house_model.pkl")
    yield
    # Clean up on shutdown
    ml_models.clear()

app = FastAPI(title="House Price Estimator API", version="1.0.0", lifespan=lifespan)

@app.get("/")
def serve_frontend():
    return FileResponse("app/static/index.html")

@app.get("/health")
def health_check():
    return {"status": "ok", "model_loaded": "house_price" in ml_models}

@app.post("/predict", response_model=PredictionResponse)
def predict_price(house: HouseFeatures):
    features = np.array([[
        house.med_inc, house.house_age, house.ave_rooms, house.ave_bedrms,
        house.population, house.ave_occup, house.latitude, house.longitude
    ]])
    prediction = ml_models["house_price"].predict(features)[0] * 100000
    return PredictionResponse(estimated_price=round(float(prediction), 2))
