FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    APP_HOST=0.0.0.0

# 1: залежності ставляться окремим шаром до копіювання коду для кешування
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# 2: копіюємо лише src/, без .env та зайвих файлів
COPY src/ ./src/

# 3: процес запускається не від root
RUN useradd --create-home --uid 1000 app && chown -R app:app /app
USER app

# 4: порт і команда запуску через python -m app
EXPOSE 8000
CMD ["python", "-m", "app"]
