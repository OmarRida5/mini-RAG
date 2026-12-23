from .BaseController import BaseController
import os

class ProjectController(BaseController):
   
    def __init__(self):
        super().__init__()

    def get_project_file_path(self, project_id: str) -> str:
    
        project_dir = os.path.join(self.files_dir, project_id)  # Define the project directory path based on the project ID

        if not os.path.exists(project_dir):
            os.makedirs(project_dir)  # Create the directory if it doesn't exist

        return project_dir