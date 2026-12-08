FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt /app/

RUN PIP_DISABLE_PIP_VERSION_CHECK=1 \
    pip install --no-cache-dir --prefer-binary -r requirements.txt

COPY app/ ./app/

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

EXPOSE 8003

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8003"]
