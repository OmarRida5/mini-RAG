from fastapi import FastAPI
from dotenv import load_dotenv
from routes import base, data

app = FastAPI()
app.include_router(base.base_router)  # Include the base router for API endpoints
app.include_router(data.data_router)  # Include the data router for file upload endpoints