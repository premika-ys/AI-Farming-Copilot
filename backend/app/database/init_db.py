from app.database.database import Base, engine

# Import ALL models
from app.models.user import User
from app.models.farmer import Farmer
from app.models.farm import Farm
from app.models.crop import Crop
from app.models.soil import Soil
from app.models.fertilizer import Fertilizer
from app.models.fertilizer_recommendation import FertilizerRecommendation
from app.models.crop_recommendation import CropRecommendation
from app.models.yield_prediction import YieldPrediction


def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")