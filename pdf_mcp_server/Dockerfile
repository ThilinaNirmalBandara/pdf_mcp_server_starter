FROM python:3.12-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download the embedding model at build time so search works offline.
ENV FASTEMBED_CACHE_PATH=/app/models
RUN python -c "from fastembed import TextEmbedding; TextEmbedding('BAAI/bge-small-en-v1.5')"

COPY server.py .
COPY tools/ tools/

RUN useradd --create-home appuser && mkdir workspace && chown appuser workspace
USER appuser

CMD ["python", "server.py"]
