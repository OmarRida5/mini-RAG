# Data routes for handling data-related API endpoints, particularly file uploads. 
# This module defines the routes and their corresponding request handlers for uploading files to the server.
import os
import aiofiles
from fastapi import APIRouter, Depends, UploadFile, status
from helpers.config import Settings, get_settings
from controllers import DataController, ProjectController
from fastapi.responses import JSONResponse
from models import ResponseSignal
import logging

logger = logging.getLogger('uvicorn.error')  # Initialize a logger for this module to log messages and errors

data_router = APIRouter(
    prefix = "/api/v1/data",
    tags = ["api_v1", "data"]
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile,
                      app_settings: Settings = Depends(get_settings)):
    
    # Validate the file's properties, i.e., its size and type, to ensure it meets the application's requirements.
    data_controller = DataController()
    is_valid, result_signal = data_controller.validate_uploaded_files(file = file)

    if not is_valid:        
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "Signal": result_signal
            }
        )

    project_dir_path = ProjectController().get_project_file_path(project_id)
    file_path = data_controller.generate_unique_filename(original_filename = file.filename, project_id = project_id)

    try:
        async with aiofiles.open(file_path, 'wb') as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                await f.write(chunk)
    except Exception as e:
        logger.error(f"Error occurred while uploading file: {e}")  # Log the error for debugging purposes, not for the user to see.
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "Signal": ResponseSignal.FILE_UPLOAD_FAILED.value,
            }
        )


    return JSONResponse(
        content={
            "Signal": ResponseSignal.FILE_UPLOAD_SUCCESS.value
            })
        
        
    
