from pydantic import BaseModel

class UploadResponse(BaseModel):
    metadata_id: str
    message: str
