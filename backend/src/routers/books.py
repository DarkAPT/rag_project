from fastapi import APIRouter
from fastapi.exceptions import HTTPException

# from ..schemas import UploadFileRequest


router = APIRouter(prefix="/api", tags=["books"])

books = [
    "Все книги",
    "Анна Каренина",
    "Преступление и наказание",
    "Война и мир"
]


@router.get("/books")
async def get_books():
    return books

# @router.post("books")
# async def add_book(request: UploadFileRequest):
#     if not request.file.filename.endswith('.txt'):
#         raise HTTPException(400, "Файл должен быть в формате .txt")
    
#     content = await request.file.read()
#     text = content.decode('utf-8')
    
    