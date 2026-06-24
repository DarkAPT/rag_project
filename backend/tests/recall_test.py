from llama_index.embeddings.huggingface import HuggingFaceEmbedding
import qdrant_client

TEST_PAIRS = [
{
"book": "Война и мир",
"question": "Как звали жену Андрея Болконского?"
},
{
"book": "Война и мир",
"question": "Почему Андрей Болконский отправился на войну?"
},
{
"book": "Война и мир",
"question": "Что увидел Андрей Болконский под Аустерлицем?"
},
{
"book": "Война и мир",
"question": "Как Пьер Безухов получил огромное наследство?"
},
{
"book": "Война и мир",
"question": "Кто такой Анатоль Курагин?"
},
{
"book": "Война и мир",
"question": "Почему Наташа Ростова отказала Болконскому?"
},
{
"book": "Война и мир",
"question": "Как умер старый князь Болконский?"
},
{
"book": "Война и мир",
"question": "Что произошло во время Бородинского сражения с Пьером?"
},
{
"book": "Война и мир",
"question": "Почему Пьер хотел убить Наполеона?"
},
{
"book": "Война и мир",
"question": "Как изменилась личность Пьера к концу романа?"
},
{
    "book": "Преступление и наказание",
    "question": "Почему Раскольников совершил убийство?"
},
{
    "book": "Преступление и наказание",
    "question": "Кого убил Раскольников?"
},
{
    "book": "Преступление и наказание",
    "question": "Как звали сестру Раскольникова?"
},
{
    "book": "Преступление и наказание",
    "question": "Кто такая Соня Мармеладова?"
},
{
    "book": "Преступление и наказание",
    "question": "Почему Соня поддерживала Раскольникова?"
},
{
    "book": "Преступление и наказание",
    "question": "Какую роль сыграл следователь Порфирий Петрович?"
},
{
    "book": "Преступление и наказание",
    "question": "Почему Свидригайлов покончил с собой?"
},
{
    "book": "Преступление и наказание",
    "question": "Как Раскольников признался в преступлении?"
},
{
    "book": "Преступление и наказание",
    "question": "Что произошло с Мармеладовым?"
},
{
    "book": "Преступление и наказание",
    "question": "Как заканчивается роман?"
},

{
    "book": "Анна Каренина",
    "question": "Почему Анна Каренина познакомилась с Вронским?"
},
{
    "book": "Анна Каренина",
    "question": "Кто был мужем Анны Карениной?"
},
{
    "book": "Анна Каренина",
    "question": "Почему Анна ушла от мужа?"
},
{
    "book": "Анна Каренина",
    "question": "Как развивались отношения Анны и Вронского?"
},
{
    "book": "Анна Каренина",
    "question": "Кто такой Константин Левин?"
},
{
    "book": "Анна Каренина",
    "question": "Почему Кити сначала отказала Левину?"
},
{
    "book": "Анна Каренина",
    "question": "Почему Левин считается одним из главных героев романа?"
},
{
    "book": "Анна Каренина",
    "question": "Как изменилась жизнь Анны после разрыва с обществом?"
},
{
    "book": "Анна Каренина",
    "question": "Почему Анна Каренина покончила с собой?"
},
{
    "book": "Анна Каренина",
    "question": "Чем заканчивается история Левина?"
}

]


def run_recall_test():
    embed_model = HuggingFaceEmbedding(
                                    model_name="intfloat/multilingual-e5-base",
                                )

    qd = qdrant_client.QdrantClient(
                    host="qdrant",
                    port=6333,
                )

    def recall_at_k(pairs: list[dict], k: int) -> float:
        hits = 0
        for pair in pairs:
            q_vec = embed_model.get_text_embedding("query: " + pair["question"])
            results = qd.query_points(
                collection_name="books",
                query=q_vec,
                limit=k,
                with_payload=True
            ).points
            
            if any(r.payload.get("book") == pair["book"] for r in results):
                hits += 1
        return hits / len(pairs)
    
    print("Оценка качества поиска:")
    for k in [1, 3, 5]:
        score = recall_at_k(TEST_PAIRS, k)
        status = "✓" if score >= 0.7 else "✗"
        print(f"  Recall@{k} = {score:.2f}  {status}")
        
if __name__ == "__main__":
    run_recall_test()