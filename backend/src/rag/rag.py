import os
import pathlib
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from llama_index.core import Settings,StorageContext, VectorStoreIndex, load_index_from_storage
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.qdrant import QdrantVectorStore
from llama_index.core.vector_stores import MetadataFilters, ExactMatchFilter
from openai import OpenAI

from .docs import DocumentChunking


class VectorStorage:
    def __init__(self, collection_name:str = "books", embedding_model_name:str = "intfloat/multilingual-e5-base", index_store_path = "./index_store") -> None:
        self.collection_name = collection_name
        self.embedding_model = HuggingFaceEmbedding(
                                    model_name=embedding_model_name,
                                    query_instruction="query: ",
                                    text_instruction="passage: "
                                )
        self.client = None
        self.index_store_path = index_store_path
        self._create_storage()
        self.index = None
        
        Settings.embed_model = self.embedding_model
        
    def _connect_qdrant(self):
        try:  
            self.client = QdrantClient(
                host="qdrant",
                port=6333,
            )
            
            if not self.client.collection_exists(self.collection_name):
                print(f"Коллекция: '{self.collection_name}' в qdrant не существует и будет автоматически создана")
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(size=768, distance=Distance.COSINE)
                )
        except Exception as e:
            print("Возникла ошибка при подключении к qdrant или при создании коллекции: " + str(e))
            raise
        
    def _create_storage(self):
        if not self.client:
            self._connect_qdrant()
            
        os.makedirs(self.index_store_path, exist_ok=True)
        
        self.qdrant_vector_store = QdrantVectorStore(
            collection_name=self.collection_name,
            client=self.client,
            batch_size=32
        )
        
        path = pathlib.Path(self.index_store_path) / "docstore.json"
        
        if path.exists():
            self.storage = StorageContext.from_defaults(
                vector_store=self.qdrant_vector_store,
                persist_dir=self.index_store_path)
        else:
            self.storage = StorageContext.from_defaults(
                vector_store=self.qdrant_vector_store
            )
        return self
    
    def add_nodes(self,path:str = None,ru_name:str = None):
        if path:
            nodes = DocumentChunking().get_nodes(path,ru_name)
        else:
            nodes = DocumentChunking().get_nodes()

        try:
            self.index = load_index_from_storage(self.storage)
            self.index.insert_nodes(nodes)
        except (ValueError, FileNotFoundError):
            self.index = VectorStoreIndex(nodes=nodes,storage_context=self.storage, embed_model=self.embedding_model)
        
        self.storage.persist(self.index_store_path)
        return self
    

class QaEngine:
    def __init__(self, vector_storage:VectorStorage) -> None:
        self.vector_storage = vector_storage
        load_dotenv()
        self.llm_client = OpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com/v1",
    )
    
    def get_nodes(self, question:str, book_name:str=None) -> list[dict]:
        filters = None
        if book_name and book_name != "Все книги":
            filters = MetadataFilters(
                filters=[
                    ExactMatchFilter(
                        key="book",
                        value=book_name
                    )
                ]
            )
        retriever = self.vector_storage.index.as_retriever(similarity_top_k=5,filters=filters)
        nodes = retriever.retrieve(question)

        return nodes
    
    def get_context(self,nodes) -> str:
        context = "\n\n---\n\n".join(
                [
            f"""Книга: {node.node.metadata.get('book')}
            Глава: {node.node.metadata.get('chapter')}
            Часть: {node.node.metadata.get('section')}

            {node.node.text}"""
                    for node in nodes
                ]
            )
        
        return context
    
    def get_hits(self,nodes) -> list[dict]:
        hits = []
        for node in nodes:
            hit = {
                "source": node.node.metadata.get("book", "Unknown"),
                "score": round(node.score,2),
                "text": 
                        f"""Книга: {node.node.metadata.get('book')}
                        Глава: {node.node.metadata.get('chapter')}
                        Часть: {node.node.metadata.get('section')}

                        {node.node.text}"""
            }
            hits.append(hit)
            
        return hits
        
    
    def get_response(self,question:str,book_name:str=None):
        nodes = self.get_nodes(question,book_name)
        context = self.get_context(nodes)
        prompt = f"""
        Ты — литературный ассистент.

        Используй только информацию из предоставленных фрагментов произведения.

        Правила:
        - Если информации недостаточно для ответа, скажи: "Я не знаю"
        - Не придумывай факты, события, персонажей или цитаты.
        - Если вопрос задан на русском языке — отвечай на русском.
        - Если вопрос задан на английском языке — отвечай на английском.
        - Укажи номер главы или глав и из какой части главы, из которых была получена информация.
        - Если в найденных фрагментах есть частичный ответ, сформулируй его явно и укажи, какая информация отсутствует

        Фрагменты произведения:
        {context}

        Вопрос:
        {question}

        Ответ:
        """
        llm_response = self.llm_client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
        )
        
        response = {
            "answer": str(llm_response.choices[0].message.content),
            "hits": self.get_hits(nodes)
        }
        
        return response