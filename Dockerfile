FROM python:3.12-slim

WORKDIR /app
LABEL org.opencontainers.image.source="https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi"

# Конфігурація сервісу надходить із середовища контейнера.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    APP_HOST=0.0.0.0

# Зміни в src/ не скидають кеш шару із залежностями.
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/

# Сервіс працює з правами окремого користувача.
RUN useradd --create-home --uid 1000 app && chown -R app:app /app
USER app

# Використовуємо ту саму точку входу, що й make run.
EXPOSE 8000
CMD ["python", "-m", "app"]
