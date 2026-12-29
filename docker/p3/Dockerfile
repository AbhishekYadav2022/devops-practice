FROM python:3.12-slim AS builder

WORKDIR /build

RUN apt-get update && \
    apt-get install -y --no-install-recommends build-essential

COPY requirements.txt .

RUN pip wheel \
    --no-cache-dir \
    --wheel-dir=/wheels \
    -r requirements.txt

FROM python:3.12-slim AS production

WORKDIR /app

COPY --from=builder /wheels /wheels

RUN pip install --no-cache-dir /wheels/* && \
    rm -rf /wheels

COPY main.py .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]