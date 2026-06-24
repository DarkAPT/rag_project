# Literature RAG

RAG-система для вопросов по художественной литературе на основе LlamaIndex, ChromaDB и локальных LLM.

Проект позволяет задавать вопросы по произведениям и получать ответы только на основе текста выбранной книги.

## Возможности

* Поиск по произведениям:

  * Анна Каренина
  * Преступление и наказание
  * Война и мир
* Фильтрация поиска по выбранной книге
* Семантический поиск с использованием мультиязычных эмбеддингов
* Поддержка вопросов на русском языке по англоязычным текстам
* Отображение главы и части произведения в ответах
* Веб-интерфейс
* Docker-развертывание

---

## Технологии

### Backend

* FastAPI
* LlamaIndex
* Qdrant

### Frontend

* React
* HTML/CSS
* JavaScript

### DevOps

* Docker
* Docker Compose

---

## API

### Получение ответа

```http
POST /api/request
```

Запрос:

```json
{
  "question": "Как звали жену Андрея Болконского?",
  "book_name": "Война и мир"
}
```

Ответ:

```json
{
  "message": "Жену Андрея Болконского звали Лиза.",
  "hits": [
    {
        "source": "Война и мир",
        "score": 0.79,
        "text":"Книга: Война и мир \n Глава: I \n Часть(том/книга): 4 \n текст главы"
    },
  ]
}
```

---

### Проверка состояния сервиса

```http
GET /api/health
```

Ответ:

```json
{
  "status": "ok",
  "chunks_indexed": 12345
}
```

---

## Запуск через Docker

### Сборка

```bash
docker compose build
```

### Запуск

```bash
docker compose up
```

Чат будет доступен по адресу:

```text
http://localhost:5173
```

---

## Структура проекта

```text
RAG_PROJECT/
│
├── backend/                     # Backend часть приложения (FastAPI + RAG)
│   │
│   ├── data/                    # Исходные литературные произведения
│   │   └── docs/
│   │       ├── anna_karenina.txt
│   │       ├── crime_and_punishment.txt
│   │       └── war_and_peace.txt
│   │
│   ├── src/                     # Основной исходный код backend
│   │   │
│   │   ├── rag/                 # Логика RAG-системы
│   │   │   ├── docs.py          # Загрузка книг и разбиение на главы/чанки
│   │   │   └── rag.py           # Retrieval и генерация ответа
│   │   │
│   │   ├── routers/             # API маршруты FastAPI
│   │   │   ├── books.py         # Получение списка доступных книг
│   │   │   └── rag.py           # Endpoint для запросов к RAG
│   │   │
│   │   ├── main.py              # Точка входа FastAPI приложения
│   │   └── schemas.py           # Pydantic-схемы запросов и ответов
│   │
│   ├── tests/                   # Тесты
│   │   ├── api_test.py          # Тестирование API
│   │   └── recall_test.py       # Оценка качества retrieval (Recall@K)
│   │
│   ├── requirements.txt         # Python зависимости
│   └── dockerfile               # Docker образ backend
│
├── frontend/                    # React frontend
│   │
│   ├── src/
│   │   │
│   │   ├── app/                 # Конфигурация приложения
│   │   │   ├── routing/         # Настройка маршрутизации React
│   │   │   └── styles/          # Глобальные стили
│   │   │
│   │   ├── components/          # Переиспользуемые UI-компоненты
│   │   │
│   │   ├── pages/               # Страницы приложения
│   │   │
│   │   └── main.jsx             # Точка входа React приложения
│   │
│   ├── package.json             # Зависимости frontend
│   ├── vite.config.js           # Конфигурация Vite
│   ├── eslint.config.js         # Настройки ESLint
│   ├── dockerfile               # Docker образ frontend
│   └── README.md                # Автогенерируемая документация frontend
│
├── docker-compose.yml           # Запуск всех сервисов проекта
├── .dockerignore                # Исключения для Docker
└── .gitignore                   # Исключения для Git
```

## Запуск тестов

### Запуск pytest

```bash
docker compose exec backend pytest
```

### Запуск recall test

```bash
docker compose exec backend python tests/recall_test.py
```