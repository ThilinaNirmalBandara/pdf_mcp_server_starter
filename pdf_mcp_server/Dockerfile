FROM python:3.12-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY server.py .
COPY tools/ tools/

RUN useradd --create-home appuser && mkdir workspace && chown appuser workspace
USER appuser

CMD ["python", "server.py"]
