FROM python:3.11-slim

WORKDIR /app

# Install PyTorch CPU-only (smaller image)
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

# Install trace engine
COPY packages/trace-engine /app/trace-engine
RUN pip install --no-cache-dir /app/trace-engine

# Install backend dependencies
COPY packages/backend /app/backend

WORKDIR /app/backend

RUN pip install --no-cache-dir .

EXPOSE 8000

CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
