from fastapi import UploadFile
from .BaseController import BaseController
from .ProjectController import ProjectController
from models import ResponseSignal
import re, os

class DataController(BaseController):
    """
    Controller class for handling data-related operations, particularly file uploads.
    This class provides methods to validate and process uploaded files.
    """
    def __init__(self):
        super().__init__()  # Call the constructor of the BaseController to initialize app_settings
        self.file_scale = 1024 * 1024  # Scale factor to convert MB to bytes

    def validate_uploaded_files(self, file: UploadFile) -> bool:
        """
        Validates the uploaded file based on its type (txt/pdf) and size.
        """
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value
        
        if file.size > self.app_settings.FILE_MAX_SIZE_MB * self.file_scale:
            return False, ResponseSignal.FILE_SIZE_EXCEEDS_LIMIT.value

        return True, ResponseSignal.FILE_VALIDATION_SUCCESS.value

    def generate_unique_filename(self, original_filename: str, project_id: str) -> str:

        random_filename = self.generate_random_string()  # Generate a random string for uniqueness
        project_path = ProjectController().get_project_file_path(project_id = project_id)  # Get the project directory path
        cleaned_filename = self.get_clean_filename(original_filename = original_filename)  # Clean the original filename to remove harmful characters

        new_file_path = os.path.join(project_path, f"{random_filename}_{cleaned_filename}")  # Construct the new file path with the random string and cleaned filename

        while os.path.exists(new_file_path):  # Check if the generated file path already exists
            random_filename = self.generate_random_string()  # Generate a new random string if the file path exists
            new_file_path = os.path.join(project_path, f"{random_filename}_{cleaned_filename}")  # Update the file path with the new random string

        return new_file_path  # Return the unique file path for the uploaded file

    def get_clean_filename(self, original_filename: str):
        """
        Cleans the original filename by removing any potentially harmful characters.
        """
        # Use regex to remove any characters that are not alphanumeric, underscores, hyphens, or dots
        clean_filename = re.sub(r'[^\w\-.]', '_', original_filename.strip())  # Replace invalid characters with underscores and strip whitespace 
        return clean_filename
