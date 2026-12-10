from pydantic import BaseModel, Field

class HouseFeatures(BaseModel):
    med_inc: float = Field(..., gt=0, example=8.3)
    house_age: float = Field(..., ge=1, le=100, example=41)
    ave_rooms: float = Field(..., gt=0, example=6.9)
    ave_bedrms: float = Field(..., gt=0, example=1.0)
    population: float = Field(..., gt=0, example=322)
    ave_occup: float = Field(..., gt=0, example=2.5)
    latitude: float = Field(..., ge=32.0, le=42.0, example=37.88)
    longitude: float = Field(..., ge=-125.0, le=-114.0, example=-122.23)

class PredictionResponse(BaseModel):
    estimated_price: float
    currency: str = "USD"
