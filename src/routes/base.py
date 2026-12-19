# This file is used to define the base routes for the FastAPI application. 
# It includes a health check endpoint and a root endpoint that returns a welcome message.
from fastapi import APIRouter
from helpers.config import get_settings

base_router = APIRouter(
    prefix ="/api/v1",
    tags=["api_v1"]
)

# Root endpoint that returns a default welcome message
@base_router.get("/")
async def welcome():
    return {"message": "Welcome to the FastAPI application!"}


# Health check endpoint to verify if the API is running smoothly
@base_router.get("/health")
async def health_check():
    
    app_settings = get_settings()
    
    app_name = app_settings.APP_NAME
    app_version = app_settings.APP_VERSION

    return {"message": "API is running smoothly!",
            "App Name": app_name,
            "Version": app_version
            }