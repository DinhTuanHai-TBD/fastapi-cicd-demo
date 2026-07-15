# Lightweight Python runtime for the FastAPI application.
FROM python:3.12-slim

# Avoid bytecode files and flush logs directly to Docker logs.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /code

# Keep dependencies in a separate layer so it can be cached between builds.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
