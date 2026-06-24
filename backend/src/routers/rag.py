from fastapi import APIRouter, Depends, Request
from fastapi.exceptions import HTTPException
from qdrant_client import QdrantClient

from src.schemas import RAG_Request, RAG_Response, HealthCheckResponse


router = APIRouter(prefix="/api", tags=["rag"])

def get_engine(request: Request):
    return request.app.state.engine

@router.post("/request")
async def search(request: RAG_Request,
                 engine = Depends(get_engine)):
    if request.question is None:
        raise HTTPException(400, "Запрос должен содержать вопрос")
    if not request.question.strip():
        raise HTTPException(
            status_code=422,
            detail="Вопрос не может быть пустым"
        )
    try:
        response = engine.get_response(request.question, request.book_name)
    except Exception as e:
        print(str(e))
        raise HTTPException(500,"Ошибка при отправке запроса")
    return RAG_Response(message=response["answer"], hits=response["hits"])

@router.get("/health")
async def health_check():
    try:
        client = QdrantClient(
                    host="qdrant",
                    port=6333,
                )
        collection_info = client.get_collection(collection_name="books")
        return HealthCheckResponse(status="ok", chunks_indexed=collection_info.points_count)
    except Exception as e:
        raise HTTPException(500,"Ошибка при подключении к серверу")