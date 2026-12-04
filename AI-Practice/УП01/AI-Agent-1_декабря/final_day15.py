import os
import logging
from pathlib import Path
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import ChatMessage
from prompts import SYSTEM_PROMPT
from tools import run_agent

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")
key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")

logger = logging.getLogger()
logger.setLevel(logging.INFO)
fh = logging.FileHandler(ROOT / "app.log", encoding="utf-8")
fh.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
logger.addHandler(fh)

print("Помощник по выбору фильмов")
print("Команды управления")
print("'выход' - завершить работу")
print("'очистить' - начать новый разговор (сбросить историю)")
print("'история' - посмотреть текущее состояние памяти чата\n")

messages = [
    ChatMessage(
        role="system",
        content=SYSTEM_PROMPT,
    )
]

logging.info("Программа запущена")

with GigaChat(
    credentials=key,
    scope=scope,
    model="GigaChat-2",
    ca_bundle_file=str(ROOT / "certs" / "Russian_Trusted_Root_CA.cer"),
    timeout=60,
) as client:
    while True:
        raw_input = input("\nНапишите ваши предпочтения и я выберу фильм специально для вас или введите команду: ")
        command_candidate = raw_input.strip().lower()

        if command_candidate == "выход":
            logging.info("Пользователь завершил работу")
            print("До свидания")
            break
        if command_candidate == "очистить":
            messages = [messages[0]]
            logging.info("История диалога очищена")
            print("\n[История диалога очищена.]")
            continue
        if command_candidate == "история":
            print(f"\nКоличество сообщений в истории: {len(messages)}")
            print("Роли сообщений по порядку:")
            for msg in messages:
                print(f"роль: {msg.role}")
            continue
        if not raw_input.strip():
            logging.warning("Пользователь ввёл пустой текст")
            print("\nошибка: пустое сообщение")
            continue

        logging.info("Получен пользовательский запрос")
        messages.append(
            ChatMessage(
                role="user",
                content=raw_input.strip(),
            )
        )

        print("\nОтправляем запрос...")
        logging.info("Запрос отправлен")
        try:
            tool, answer, sources = run_agent(client, raw_input.strip())

            print(f"\nОтвет от ИИ-помощника [{tool}]:")
            print(answer)
            if sources:
                print("Источники:", ", ".join(sources))

            messages.append(
                ChatMessage(
                    role="assistant",
                    content=answer,
                )
            )
            logging.info("Ответ получен")
            logging.info("Запрос к API выполнен успешно")

            print(f"Длина истории сообщений: {len(messages)}")

            if len(messages) > 7:
                messages = [messages[0]] + messages[-6:]
                logging.info("История обрезана")
        except Exception as e:
            logging.error("Ошибка API: %s", e)
            print("Не удалось выполнить запрос. Проверьте ключ и подключение.")