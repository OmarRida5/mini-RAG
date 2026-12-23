from helpers.config import Settings, get_settings
import os
import random, string

class BaseController:
    """
    Base controller class for handling common operations across different controllers.
    This class can be extended by other controllers to inherit common functionality.
    """
    def __init__(self):
        self.app_settings = get_settings()  # Initialize the application settings using the get_settings function
        
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Get the directory of the current file
        self.files_dir = os.path.join(self.base_dir, "assets/files") # Define the file upload path relative to the current file's directory

    def  generate_random_string(self, length: int = 12) -> str:
        """
        Generates a random string of specified length.
        This can be used for creating unique identifiers or filenames.
        """
        letters = string.ascii_letters + string.digits  # Define the character set to include letters and digits
        return ''.join(random.choice(letters) for _ in range(length))  # Generate a random string by selecting random characters from the defined set