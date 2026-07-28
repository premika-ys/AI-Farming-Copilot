from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.core.exceptions import register_exception_handlers
from app.middleware.logging import LoggingMiddleware
from app.api.farmers import router as farmers_router
from app.api.farms import router as farms_router
from app.api.crops import router as crops_router
from app.api.weather import router as weather_router
from app.api.soil import router as soil_router
from app.api import fertilizer
from app.api import fertilizer_ai
from app.api.crop_recommendation import (
    router as crop_recommendation_router,
)
from app.api.disease_detection import router as disease_detection_router

from app.api.yield_prediction import (
    router as yield_prediction_router,
)
from app.models.fertilizer_recommendation import FertilizerRecommendation
app = FastAPI(
    title="AI Farming Copilot",
    version="1.0.0",
)
app.add_middleware(LoggingMiddleware)
register_exception_handlers(app)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(farmers_router)
app.include_router(farms_router)
app.include_router(crops_router)
app.include_router(weather_router)
app.include_router(soil_router)
app.include_router(crop_recommendation_router)
app.include_router(fertilizer.router)
app.include_router(yield_prediction_router)
app.include_router(fertilizer_ai.router)
app.include_router(disease_detection_router)

# for route in app.routes:
#     print(route.path)


@app.get("/")
def root():
    return {"message": "AI Farming Copilot API"}


@app.get("/health")
def health():
    return {"status": "healthy"}