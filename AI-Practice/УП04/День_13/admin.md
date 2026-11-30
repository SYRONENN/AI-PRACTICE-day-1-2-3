Руководство администратора
1 Получение проекта и проверка среды
Рабочая папка: ~/projects
Команды:
git clone github.com
cd AI-PRACTICE-day-1-2-3/AI-Practice/УП01/AI-Agent
Ожидаемый результат: в каталоге находятся файлы Dockerfile, compose.yaml, requirements.txt, final_day15.py и папка certs
Проверка Docker и Compose в рабочей папке ~/projects/AI-PRACTICE-day-1-2-3/AI-Practice/УП01/AI-Agent:
Команды:
sudo docker version --format '{{.Server.Version}}'
sudo docker compose version
Ожидаемый результат: отображаются версии Docker 29.10.0 и Compose v5.8.0
2 Файлы вне Git и настройка секретов
В репозиторий не входят локальный файл .env (секретный ключ API)
Создание локального .env в рабочей папке ~/projects/AI-PRACTICE-day-1-2-3/AI-Practice/УП01/AI-Agent:
Команды:
cp .env.example .env
chmod 600 .env
nano .env
Ожидаемый результат: создан защищённый файл .env с переменной окружения
Переменные окружения (без значений):
      GIGACHAT_CREDENTIALS — ключ для подключения к GigaChat-2 API
3 Проверка конфигурации, сборка и запуск
Все команды выполняются в рабочей папке ~/projects/AI-PRACTICE-day-1-2-3/AI-Practice/УП01/AI-Agent
    1. Проверка конфигурации и имени сервиса:
Команды:
sudo docker compose config --quiet
sudo docker compose config --services
Ожидаемый результат: первая команда завершается без ошибок, вторая выводит имя сервиса agent
    2. Сборка образа:
Команда:
sudo docker compose build
Ожидаемый результат: успешная сборка образа my-ai-agent:1.0
    3. Запуск консольного агента:
Команда:
sudo docker compose run --rm agent
Ожидаемый результат: запуск интерактивного диалога
4 Остановка и повторный запуск
Для штатного завершения введите команду выход
Для проверки оставшихся контейнеров и остановки сети выполните:
sudo docker compose ps -a
sudo docker compose down

Ожидаемый результат: запущенных контейнеров нет, сеть ai-agent_default удалена
Для повторного запуска снова выполните sudo docker compose run --rm agent 
5 Резервирование и восстановление
Перед внесением изменений создайте резервную копию локальных файлов вне репозитория:
mkdir -p ~/backups/ai-agent
cp .env compose.yaml Dockerfile requirements.txt ~/backups/ai-agent/
