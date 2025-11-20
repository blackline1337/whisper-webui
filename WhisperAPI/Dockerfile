# let's build the API and all it's dependencies
FROM tiangolo/uvicorn-gunicorn-fastapi:python3.11-slim AS builder

WORKDIR /app
COPY ./src ./app

# we need to install whisper deps
RUN pip install -U openai-whisper setuptools-rust
RUN apt update && apt install ffmpeg -y

