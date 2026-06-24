import re

from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter

import os
from pathlib import Path

def get_project_root() -> Path:
    """Возвращает корневую папку проекта"""
    return Path(__file__).parent.parent.parent.parent

def get_data_path(relative_path: str) -> str:
    """Преобразует относительный путь в абсолютный относительно корня проекта"""
    root = get_project_root()
    return str(root / relative_path)


class DocumentLoader:
    def __init__(self) -> None:
        pass
    
    def load_book(self,input_path) -> str:
        abs_path = get_data_path(input_path)
        try:
            with open(abs_path,"r",encoding="utf-8") as file:
                raw_text = file.read()
                
            return(self._clean_text(raw_text))
                
        except FileNotFoundError:
            print(f"Файл не найден: {abs_path}")
    
    def _clean_text(self,text:str) -> str:
        start_marker = "*** START OF THE PROJECT GUTENBERG EBOOK"
        end_marker   = "*** END OF THE PROJECT GUTENBERG EBOOK"
        
        start = text.find(start_marker)
        end = text.find(end_marker)
        
        if start == -1 and end == -1:
            return text
        
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        
        return text[start:end]
        
    def get_chapters(self, path, ru_book_name):
        text = self.load_book(path)

        pattern = re.compile(
            r'^\s*(CHAPTER|ГЛАВА|PART|ЧАСТЬ|BOOK|КНИГА)\s+([^\n]+)',
            re.IGNORECASE | re.MULTILINE
        )

        matches = list(pattern.finditer(text))
        
        if len(matches) < 2:
            return [
                {
                    "number": None,
                    "part/book": 1,
                    "epilogue": False,
                    "text": text.replace("\n"," ")
                }
            ]
        
        chapters = []
        part = 0
        is_epilogue = False
        for i, match in enumerate(matches):
            start = match.end()
            end = matches[i+1].start() if i+1 < len(matches) else len(text)

            chapter_text = text[start:end].strip()

            if len(chapter_text) < 500:
                continue
            
            chapter_number = match.group(2)
            
            if chapter_number in ("1","I"):
                part += 1

            chapters.append({
                "book":ru_book_name,
                "header": match.group(0).strip(),
                "number": chapter_number,
                "part/book":part,
                "epilogue": is_epilogue,
                "text": chapter_text.replace("\n"," ")
            })
            
            if is_epilogue:
                continue
            else:
                is_epilogue = "epilogue" in chapter_text.lower()

        return chapters
    
class DocumentChunking:
    def __init__(self) -> None:
        self.splitter = SentenceSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        
        self.doc_loader = DocumentLoader()
        
        self.docs = []

        self.books = [
            {
                "path": "backend/data/docs/anna_karenina.txt",
                "ru_name": "Анна Каренина"
            },
            {
                "path": "backend/data/docs/crime_and_punishment.txt",
                "ru_name": "Преступление и наказание"
            },
            {
                "path": "backend/data/docs/war_and_peace.txt",
                "ru_name": "Война и мир"
            }
        ]
    
    def load_docs(self,path:str, ru_name:str):
        try:
            chapters = self.doc_loader.get_chapters(
                path,
                ru_name
            )
            
            for chapter in chapters:
                self.docs.append(
                    self._chapter_to_document(ru_name, chapter,path)
                )
                    
        except Exception as e:
            print("Ошибка при загрузке данных: " + str(e))
            raise
            
    def _chapter_to_document(self, ru_name, chapter,path):
        return Document(
            text=chapter["text"],
            metadata={
                "book": ru_name,
                "chapter": chapter["number"],
                "section": chapter["part/book"],
                "epilogue": chapter["epilogue"],
                "file_name": path
            }
        )
        
    def get_nodes(self, path=None, ru_name=None):
        if path:
            self.load_docs(path,ru_name)
        elif not self.docs:
            for book in self.books:
                print("Загрузка векторов книги: " + book["ru_name"])
                self.load_docs(book["path"],book["ru_name"])
        
        nodes = []
        
        nodes.extend(
            self.splitter.get_nodes_from_documents(
                self.docs
            )
        )
        
        return nodes