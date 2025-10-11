# syntax=docker/dockerfile:1
FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# System dependencies for OpenCV and PyTorch (CPU)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy only requirements first for better caching
COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt gunicorn gevent

# Copy the rest of the app
COPY . .

# Expose port
EXPOSE 8080

# Env for Flask host/port
ENV PORT=8080 \
    HOST=0.0.0.0 \
    FLASK_ENV=production

# Use gunicorn to serve Flask app (module:app)
CMD ["gunicorn", "-k", "gevent", "-w", "2", "-b", "0.0.0.0:8080", "app:app"]
