python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python final_day15.py

# Помощник по выбору фильмов
ИИ-агент на базе GigaChat. Подбирает фильмы и сериалы по предпочтениям пользователя.

## Возможности
- диалог с пользователем
- подбор фильма по жанру, настроению и другим параметрам
- история чата
- команды: выход, очистить, история

## Модель
GigaChat-2 (Sber)

## Требования
- Python 3.8+
- ключ GigaChat
- сертификат Russian_Trusted_Root_CA.cer


## Запуск

Создаем окружение с доступом к системным библиотекам и включаем его
python3 -m venv --system-site-packages venv
source venv/bin/activate

Создаем файл .env и открываем его в редакторе
touch .env

python3 final_day15.py

## Ограничения
- нужен интернет и рабочий ключ
- путь к сертификату нужно проверить


## Запуск в Docker

Для запуска потребуются установленный Docker (с Compose v2+), локальный файл `.env` с рабочим ключом GigaChat и корневой сертификат в папке `certs/`.

### Через Docker
```bash
sudo docker build -t my-ai-agent:1.0 .
sudo docker run -it --name my-ai-run --env-file .env my-ai-agent:1.0
```

### Через Docker Compose
```bash
sudo docker compose build
sudo docker compose run --rm agent
```



## База знаний SQLite, RAG и инструменты (Практика 1 декабря)

### Структура новых модулей
- knowledge/ — корпус текстовых документов по теме кино
- knowledge_base.db — база данных SQLite с таблицей `chunks` (`id`, `source`, `content`, `embedding`, `model`).
- store.py — нарезка документов (80 слов, шаг 60), расчёт векторов TF-IDF (`tf-idf-v1`) и косинусный поиск.
- rag.py — поиск топ-3 фрагментов в SQLite и генерация ответа GigaChat с указанием источников.
- tools.py — маршрутизатор инструментов (`search` и калькулятор длительности просмотра `watch_time` с валидацией входных чисел).
- check_models.py — проверка доступных моделей генерации через API GigaChat.

### Создание и заполнение базы знаний
1. Ручное создание базы `knowledge_base.db` и таблицы `chunks` выполняется через SQLiteStudio
2. Автоматическая индексация корпуса и проверка локального поиска:

   python3 store.py
   ```
3. Запуск агента с поддержкой RAG и инструментов:

   python3 final_day15.py