import sys
from fastapi import FastAPI
from llama_index.core import load_index_from_storage
from fastapi.middleware.cors import CORSMiddleware
from src.routers import rag, books
from src.rag.rag import VectorStorage, QaEngine
import os
import uvicorn

os.environ["TOKENIZERS_PARALLELISM"] = "false"

FLAG_FILE = ".data_loaded"

async def lifespan(app: FastAPI):
    vector_storage = VectorStorage()
    try:
        vector_storage.index = load_index_from_storage(vector_storage.storage)
        print("Данные загружены в бд")
    except ValueError:
        vector_storage.add_nodes()
        open(".data_loaded", "w").close()
    engine = QaEngine(vector_storage=vector_storage)
    app.state.vector_storage = vector_storage
    app.state.engine = engine
        
    yield

app = FastAPI(
    title="RAG система",
    version="0.0.1",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(rag.router)
app.include_router(books.router)


if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host = "0.0.0.0",
        port = 8000,
        reload = True
    )