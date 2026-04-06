# Market Intelligence API — Dockerfile
#
# OPPIMISAIHEET:
#   Multi-stage build    Builder asentaa riippuvuudet, runtime kopioi vain tarvittavan
#   Layer caching        requirements.txt kopioidaan ENSIN -> cache säilyy
#   Non-root user        Tietoturva: kontti ei aja root-oikeuksilla
#   HEALTHCHECK          Docker tietää onko kontti terve
#   OCI labels           Standardoidut metatiedot imagelle
#
# KÄYTTÖ:
#   docker build -t market-intel-api .
#   docker run -p 8000:8000 --env-file .env market-intel-api
#   docker run -p 8000:8000 -e USE_SYNTHETIC_DATA=true market-intel-api

# ==============================================================
# Stage 1: Builder — asentaa riippuvuudet erilliseen kansioon
# ==============================================================
FROM python:3.11-slim AS builder

WORKDIR /build

# Kopioi VAIN requirements.txt ensin -> Docker layer cache toimii!
COPY requirements.txt .

# Asenna riippuvuudet /install-kansioon (ei /usr/local)
# --no-cache-dir: pienempi image (ei pip-cachea)
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ==============================================================
# Stage 2: Runtime — kevyt tuotantoimage
# ==============================================================
FROM python:3.11-slim

# OCI-standardin labels
LABEL org.opencontainers.image.title="Market Intelligence API"
LABEL org.opencontainers.image.description="Closure risk prediction API for Finnish companies"
LABEL org.opencontainers.image.source="https://github.com/your-username/market-intel-ml"

WORKDIR /app

# Asenna curl health checkia varten, siivoa apt-cache
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

# Kopioi asennetut riippuvuudet builder-vaiheesta
COPY --from=builder /install /usr/local

# Kopioi sovelluskoodi
COPY src/ ./src/
COPY models/ ./models/

# Non-root käyttäjä (tuotannossa kontti EI saa ajaa rootina)
RUN useradd --create-home --shell /bin/bash appuser && \
    chown -R appuser:appuser /app
USER appuser

# Ympäristömuuttujat (tuotanto-oletukset)
ENV ENVIRONMENT=production \
    LOG_LEVEL=INFO \
    LOG_FORMAT=json \
    API_HOST=0.0.0.0 \
    API_PORT=8000 \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

EXPOSE 8000

# Health check: Docker/orchestrator tietää onko kontti terve
# --start-period: odota mallin latautumista ennen ensimmäistä tarkistusta
HEALTHCHECK --interval=30s --timeout=5s --retries=3 --start-period=10s \
    CMD curl -f http://localhost:8000/health || exit 1

# Käynnistyskomento (uvicorn + 2 workeria)
CMD ["uvicorn", "src.api.app:app", \
     "--host", "0.0.0.0", \
     "--port", "8000", \
     "--workers", "2", \
     "--timeout-keep-alive", "30"]
