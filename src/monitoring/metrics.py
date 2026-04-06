"""
VAIHE 6 - Tehtävä 6.2: Prometheus-metriikat
===============================================

TEHTÄVÄT:
---------

6.2 - Prometheus-metriikat:
  - Lisää Prometheus-metriikat API-palveluun
  - Metriikat:
    * prediction_latency_seconds (Histogram)
    * prediction_requests_total (Counter)
    * model_prediction_value (Histogram)
    * active_model_info (Info/Gauge)

OPPIMISAIHEET:
--------------
- Prometheus client library: Counter, Histogram, Gauge, Info
- Metriikoiden nimeämiskäytännöt
- Labels: endpoint, model_version, status
- /metrics endpoint FastAPI:ssa
- Grafana: dashboard, panels, queries

VIHJEITÄ:
---------
- from prometheus_client import Counter, Histogram, Info, generate_latest
- Histogram: observe(value) mittaa jakaumaa (esim. latenssi)
- Counter: inc() laskee tapahtumia (esim. pyynnöt)
- FastAPI middleware latenssin mittaamiseen
- /metrics endpoint: return Response(generate_latest(), media_type="text/plain")
"""


# --- Metriikat ---

# TODO: Määrittele Prometheus-metriikat
#
# prediction_latency = Histogram(
#     "prediction_latency_seconds",
#     "Ennustuspyynnön latenssi sekunteina",
#     labelnames=["endpoint", "model_version"],
#     buckets=[0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5],
# )
#
# prediction_requests = Counter(
#     "prediction_requests_total",
#     "Ennustuspyyntöjen kokonaismäärä",
#     labelnames=["endpoint", "status", "model_version"],
# )
#
# prediction_values = Histogram(
#     "model_prediction_ml_score",
#     "Mallin ml_score (P(closed_within_24_months)) -jakauma",
#     buckets=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
# )
#
# model_info = Info(
#     "model",
#     "Aktiivisen mallin tiedot",
# )


# --- Middleware ---

# TODO: Toteuta FastAPI middleware latenssin mittaamiseen
#
# Vaihtoehto A: @app.middleware("http") -dekoraattori
# async def metrics_middleware(request, call_next):
#     """
#     Mittaa jokaisen HTTP-pyynnön latenssin.
#
#     TODO:
#         1. Tallenna aloitusaika: time.perf_counter()
#         2. Suorita pyyntö: response = await call_next(request)
#         3. Laske kesto: time.perf_counter() - start
#         4. Päivitä metriikat:
#            - prediction_latency.labels(...).observe(duration)
#            - prediction_requests.labels(...).inc()
#         5. Palauta response
#     """
#     raise NotImplementedError("Toteuta tämä funktio!")
#
# Vaihtoehto B: Erillinen funktio jota kutsutaan endpointeista
# def record_prediction_metrics(endpoint, model_version, status, latency, ml_score):
#     """
#     Tallentaa ennustuksen metriikat.
#     """
#     raise NotImplementedError("Toteuta tämä funktio!")


# --- Metrics endpoint ---

# TODO: Toteuta /metrics endpoint FastAPI:ssa
#
# from fastapi import Response
# from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
#
# @app.get("/metrics")
# def metrics():
#     """
#     Palauttaa Prometheus-metriikat.
#
#     TODO:
#         1. return Response(
#                content=generate_latest(),
#                media_type=CONTENT_TYPE_LATEST,
#            )
#     """
#     raise NotImplementedError("Toteuta tämä funktio!")


# --- Grafana Dashboard ---

# TODO: Tehtävä 6.2 - Luo Grafana dashboard
# Voit luoda dashboardin:
# 1. Manuaalisesti Grafana UI:ssa (http://localhost:3000)
# 2. Tai JSON-provisioning -tiedostona (grafana/dashboards/market-intel.json)
#
# Suositellut paneelit:
# - Prediction latency (p50, p95, p99) - Histogram
# - Request rate (requests/second) - Counter rate
# - Error rate (%) - Counter ratio
# - Prediction ml_score distribution - Histogram
# - Model version info - Table
#
# PromQL-esimerkkejä:
# - Latenssi p95: histogram_quantile(0.95, rate(prediction_latency_seconds_bucket[5m]))
# - Request rate: rate(prediction_requests_total[5m])
# - Error rate: rate(prediction_requests_total{status="error"}[5m]) / rate(prediction_requests_total[5m])
