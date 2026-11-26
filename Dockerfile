# Берем официальный образ Python
FROM python:3.12-slim

# Устанавливаем рабочую директорию внутри контейнера
WORKDIR /app

# Копируем файл с зависимостями и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь остальной код бэкенда
COPY . .

# Открываем порт 8000
EXPOSE 8000

# Команда для запуска сервера (0.0.0.0 обязательно для Docker)
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]