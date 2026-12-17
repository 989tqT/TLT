# stage 1: build react + katex + tailwind static bundle
FROM node:20-alpine AS frontend-build
WORKDIR /build/frontend
COPY TEST/frontend/package*.json ./
RUN npm ci
COPY TEST/frontend/ ./
RUN npm run build

# stage 2: python fastapi + sqlite + reportlab runtime
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TRAM_LUYEN_THI_DATA_DIR=/data

WORKDIR /app

# install vietnamese-capable truetype fonts for reportlab & matplotlib
RUN apt-get update \
    && apt-get install -y --no-install-recommends fonts-dejavu-core fonts-liberation \
    && rm -rf /var/lib/apt/lists/*

COPY TEST/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt && rm -f /tmp/requirements.txt

# copy application, source exam corpora (raw camera photos excluded via .dockerignore), and sealed homework runtime
COPY TEST/backend /app/TEST/backend
COPY TEST/config /app/TEST/config
COPY --from=frontend-build /build/frontend/dist /app/TEST/frontend/dist
COPY 2627-HCMC-T12 /app/2627-HCMC-T12
COPY 2627-HCMC-VL12 /app/2627-HCMC-VL12
COPY TUTOR_HUB/scripts /app/TUTOR_HUB/scripts
COPY TUTOR_HUB/02_homework_batches /app/TUTOR_HUB/02_homework_batches

RUN mkdir -p /data /app/TEST/data /app/TEST/reports

WORKDIR /app/TEST
EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD python -c "import os, urllib.request; urllib.request.urlopen(f'http://127.0.0.1:{os.environ.get(\"PORT\", \"8000\")}/api/health', timeout=4).read()" || exit 1

CMD ["sh", "-c", "exec uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
