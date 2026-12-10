FROM python:3.11-slim

# Prevent Python from writing .pyc files and buffer stdout logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /code

# Install dependencies first for layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files and train the model during build
COPY . .
RUN python train.py

# Create a non-root user and switch to it
RUN useradd -m appuser && chown -R appuser:appuser /code
USER appuser

EXPOSE 8000

# Use shell form so $PORT works automatically on Render/Railway/Cloud Run
CMD uvicorn app.main:app --host 0.0.0.0 --port ${PORT}
