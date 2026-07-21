# 1. Беремо офіційний легкий образ Python
FROM python:3.11-slim

# 2. Встановлюємо робочу папку всередині контейнера
WORKDIR /app

# 3. Забороняємо Python писати файли .pyc на диск і вмикаємо моментальний вивід логів
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 4. Копіюємо файл із залежностями
COPY requirements.txt .

# 5. Оновлюємо pip та встановлюємо бібліотеки
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# 6. Копіюємо весь код нашого проекту в контейнер
COPY . .

# 7. Команда для запуску FastAPI через Uvicorn (вказуємо хост 0.0.0.0, щоб бачити його з Windows)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]