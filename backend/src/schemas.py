from typing import Optional
from fastapi import UploadFile, File
from pydantic import BaseModel


class RAG_Response(BaseModel):
    message:str
    hits:list[dict]
    
class RAG_Request(BaseModel):
    question:str
    book_name: Optional[str] = None 
    
class UploadFileRequest(BaseModel):
    file: UploadFile = File(...)
    
class HealthCheckResponse(BaseModel):
    status:str
    chunks_indexed: int