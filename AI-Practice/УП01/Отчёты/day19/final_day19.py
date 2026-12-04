import math

def calc_cosine_similarity(v1, v2):
    dot = sum(a * b for a, b in zip(v1, v2))
    norm1 = math.sqrt(sum(a * a for a in v1))
    norm2 = math.sqrt(sum(b * b for b in v2))
    return dot / (norm1 * norm2)

corpus = [
    {"source": "kb_agent.txt", "chunk_id": 0, "text": "ИИ-агент использует модель GigaChat-2 для генерации ответов.", "embedding": [0.95, 0.1, 0.05, 0.0]},
    {"source": "kb_agent.txt", "chunk_id": 1, "text": "Системный промпт задаёт роль помощника и структуру ответа.", "embedding": [0.90, 0.1, 0.10, 0.0]},
    {"source": "kb_agent.txt", "chunk_id": 2, "text": "История диалога ограничена тремя последними парами сообщений.", "embedding": [0.85, 0.15, 0.1, 0.0]},
    {"source": "kb_api.txt", "chunk_id": 0, "text": "Для авторизации в API используется ключ GIGACHAT_CREDENTIALS.", "embedding": [0.1, 0.95, 0.0, 0.05]},
    {"source": "kb_api.txt", "chunk_id": 1, "text": "Ошибки сети перехватываются через try except и пишутся в app.log.", "embedding": [0.05, 0.90, 0.0, 0.1]},
    {"source": "kb_api.txt", "chunk_id": 2, "text": "Структурированный вывод реализуется через Pydantic BaseModel.", "embedding": [0.15, 0.85, 0.1, 0.0]},
    {"source": "kb_rag.txt", "chunk_id": 0, "text": "RAG дополняет запрос фрагментами из базы знаний.", "embedding": [0.1, 0.0, 0.95, 0.05]},
    {"source": "kb_rag.txt", "chunk_id": 1, "text": "Эмбеддинги преобразуют текст в векторы для семантического поиска.", "embedding": [0.05, 0.05, 0.92, 0.0]},
    {"source": "kb_deploy.txt", "chunk_id": 0, "text": "Для изоляции зависимостей используется .venv и requirements.txt.", "embedding": [0.0, 0.1, 0.0, 0.90]},
    {"source": "kb_deploy.txt", "chunk_id": 1, "text": "Контейнеризация выполняется с помощью Dockerfile и compose.yaml.", "embedding": [0.0, 0.05, 0.05, 0.96]}
]

test_queries = [
    ("Как настроить системный промпт агента?", [0.92, 0.1, 0.05, 0.0]),
    ("Как обрабатываются ошибки API и логи?", [0.05, 0.93, 0.0, 0.05]),
    ("Что нужно для запуска через Docker?", [0.0, 0.05, 0.0, 0.95])
]

for query, q_emb in test_queries:
    scores = [calc_cosine_similarity(q_emb, c["embedding"]) for c in corpus]
    best_score = max(scores)
    best_index = scores.index(best_score)
    best_chunk = corpus[best_index]
    print(f"\nВопрос: {query}")
    print(f"Источник: {best_chunk['source']} | Чанк: {best_chunk['chunk_id']} | Сходство: {round(best_score, 4)}")
    print(f"Текст: {best_chunk['text']}")