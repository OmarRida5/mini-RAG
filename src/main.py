from fastapi import FastAPI
from dotenv import load_dotenv
from routes import base

app = FastAPI()
load_dotenv(".env")  # Load environment variables from .env file
app.include_router(base.base_router)  # Include the base router for API endpoints