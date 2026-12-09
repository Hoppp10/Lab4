# Базовый образ Python
FROM python:3.10-slim

# Устанавливаем системные зависимости для PySide6 (библиотеки Qt)
# и компилятор для некоторых pip-пакетов
RUN apt-get update && apt-get install -y \
    libgl1 \
    libegl1 \
    libxkbcommon0 \
    libdbus-1-3 \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Рабочая директория внутри контейнера
WORKDIR /app

# Копируем только requirements.txt для кэширования слоев
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . .

# Открываем порт для FastAPI
EXPOSE 8000

# По умолчанию запускаем веб-сервер Uvicorn
CMD ["uvicorn", "web_main:app", "--host", "0.0.0.0", "--port", "8000"]
