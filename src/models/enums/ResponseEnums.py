from enum import Enum

class ResponseSignal(Enum):
    
    FILE_VALIDATION_SUCCESS = "File_validation_success"
    FILE_TYPE_NOT_SUPPORTED = "File_type_not_supported"
    FILE_SIZE_EXCEEDS_LIMIT = "File_size_exceeds_limit"
    FILE_UPLOAD_SUCCESS = "File_upload_success"
    FILE_UPLOAD_FAILURE = "File_upload_failure"