# syntax=docker/dockerfile:1

# ---- Build stage: install Python dependencies ----
FROM python:3.11-slim AS builder

WORKDIR /build

ENV PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# ---- Runtime stage ----
FROM python:3.11-slim AS runtime

# Non-root user to run the app
RUN useradd --create-home --shell /usr/sbin/nologin app

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH=/home/app/.local/bin:$PATH

# Bring in dependencies installed in the build stage
COPY --from=builder /root/.local /home/app/.local

# Copy only the application code needed at runtime
COPY app ./app

# Non-root user owns its own files
RUN chown -R app:app /home/app/.local /app

USER app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
