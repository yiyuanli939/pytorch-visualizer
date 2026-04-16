FROM python:3.11-slim

WORKDIR /app

# Install PyTorch CPU-only (smaller image)
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

# Install trace engine
COPY packages/trace-engine /app/trace-engine
RUN pip install --no-cache-dir /app/trace-engine

# Install backend runtime dependencies
RUN pip install --no-cache-dir fastapi "uvicorn[standard]>=0.20" "sse-starlette>=1.6"

COPY packages/backend/app /app/backend/app
COPY tutorials /app/tutorials

EXPOSE 8000

WORKDIR /app/backend

CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
