"""
VAIHE 5 - Tehtävä 5.1: FastAPI-palvelu
========================================

TEHTÄVÄT:
---------

5.1 - FastAPI-palvelu:
  - Endpointit:
    * POST /predict – ennusta yrityksen tiedoilla
    * POST /batch-predict – massaennustus
    * GET /model/info – nykyisen mallin metadata
    * GET /health – terveystarkistus
  - Lataa malli MLflow Model Registrystä
  - Pydantic request/response -skeemat

OPPIMISAIHEET:
--------------
- FastAPI: @app.get(), @app.post(), Path, Query, Body
- Pydantic BaseModel: validointi, serialisointi
- Synkroninen vs asynkroninen (async def)
- Dependency injection (Depends)
- Startup events: malli ladataan käynnistyksen yhteydessä
- Error handling: HTTPException

VIHJEITÄ:
---------
- from fastapi import FastAPI, HTTPException
- from pydantic import BaseModel, Field
- @app.on_event("startup") mallin lataamiseen
- Testaus: uvicorn src.api.app:app --reload
- Docs: http://localhost:8000/docs (automaattinen Swagger UI)

PARANNUS — SECURITY & INPUT SANITIZATION:
  Tuotanto-API:ssa tietoturva on kriittistä:
    1. Input validation Pydanticilla:
       - business_id: Field(..., pattern=r"^\\d{7}-\\d$")
       - company_form: Field(..., min_length=1, max_length=10)
       - postcode: Field(..., pattern=r"^\\d{5}$")
    2. Rate limiting:
       - pip install slowapi
       - from slowapi import Limiter
       - limiter = Limiter(key_func=get_remote_address)
       - @limiter.limit("100/minute")
    3. CORS (Cross-Origin Resource Sharing):
       - from fastapi.middleware.cors import CORSMiddleware
       - app.add_middleware(CORSMiddleware, allow_origins=[...])
    4. Älä paljasta sisäisiä virheitä käyttäjälle:
       HUONO:  raise HTTPException(500, detail=str(traceback))
       HYVÄ:   raise HTTPException(500, detail="Internal server error")
              + loggaa traceback serveripuolella

PARANNUS — LOGGING ENSIN:
  Structured logging (src/monitoring/logging_config.py) ja Prometheus-metriikat
  (src/monitoring/metrics.py) pitäisi olla käytössä ENNEN API:n toteuttamista.
  Suositeltu järjestys:
    1. Toteuta logging_config.py (configure_logging, get_logger)
    2. Toteuta metrics.py (Prometheus-metriikat)
    3. SITTEN toteuta tämä app.py käyttäen niitä:
       from src.monitoring.logging_config import get_logger
       from src.monitoring.metrics import prediction_latency, prediction_requests
       logger = get_logger("api")
       logger.info("prediction_made", business_id=..., latency_ms=...)

PARANNUS — GRACEFUL DEGRADATION:
  Mitä jos malli ei lataudu? API:n pitää silti toimia osittain:
    - /health -> palauttaa {"status": "degraded", "model_loaded": false}
    - /predict -> palauttaa 503 Service Unavailable (ei 500)
    - /model/info -> palauttaa viimeisin tunnettu tieto
  Fallback-strategia:
    try:
        prediction = primary_model.predict(features)
    except ModelPredictionError:
        logger.warning("Primary model failed, using fallback")
        prediction = simple_heuristic(features)  # esim. toimialan mediaani
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent.parent


# --- Pydantic-skeemat ---

# TODO: Määrittele CompanyInput (BaseModel)
#   - business_id: str (Y-tunnus, pattern=r"^\d{7}-\d$")
#   - company_form: str (OY, OYJ, KY, AY, TMI)
#   - registration_date: date (ISO 8601)
#   - industry_code: str (TOL-koodi)
#   - postcode: str (5 numeroa, pattern=r"^\d{5}$")
#   Käytä Field() validointiin


# TODO: Määrittele BatchInput (BaseModel)
#   - companies: list[CompanyInput]


# TODO: Määrittele PredictionOutput (BaseModel)
#   - business_id: str
#   - ml_score: float          # P(closed_within_24_months), 0-1
#   - baseline_context_score: float  # Rule-based score, 0-1
#   - risk_band: str            # "low" / "medium" / "high"
#   - top_factors: list[str]    # Feature importance / SHAP
#   - model_version: str
#   - baseline_version: str


# TODO: Määrittele BatchPredictionOutput (BaseModel)
#   - predictions: list[PredictionOutput]
#   - processing_time_ms: float


# TODO: Määrittele ModelInfo (BaseModel)
#   - model_name: str
#   - model_version: str
#   - metrics: dict
#   - features: list[str]
#   - last_trained: str


# TODO: Määrittele HealthResponse (BaseModel)
#   - status: str ("healthy" / "degraded" / "unhealthy")
#   - model_loaded: bool
#   - version: str


# --- FastAPI-sovellus ---

# TODO: Luo FastAPI-instanssi
# app = FastAPI(
#     title="Market Intelligence Connector API",
#     description="Closure risk prediction API for Finnish companies",
#     version="1.0.0",
# )


# --- Mallin lataus ---

# TODO: Globaali muuttuja mallille
# model = None

# TODO: Toteuta startup event (lifespan tai @app.on_event("startup"))
#   1. Käytä mlflow.pyfunc.load_model("models:/market-intel-closure-risk/Production")
#   2. Tallenna globaaliin muuttujaan
#   3. Käsittele virhetilanne: malli ei löydy -> loggaa varoitus, degraded mode


# --- Endpointit ---

# TODO: Toteuta POST /predict
# @app.post("/predict", response_model=PredictionOutput)
# def predict(company: CompanyInput):
#     """
#     Ennustaa yksittäiselle yritykselle P(closed_within_24_months).
#
#     Vaiheet:
#         1. Tarkista että malli on ladattu (jos ei -> 503 tai fallback baselineen)
#         2. Muunna input feature-vektoriksi (sama pipeline kuin koulutuksessa!)
#         3. Tee ennustus: model.predict() -> ml_score
#         4. Laske baseline: rule-based context_score
#         5. Määritä risk_band: low/medium/high ml_scoren perusteella
#         6. Palauta PredictionOutput
#         7. Käsittele virheet: HTTPException(status_code=500, detail="Internal server error")
#     """
#     raise NotImplementedError("Toteuta tämä funktio!")


# TODO: Toteuta POST /batch-predict
# @app.post("/batch-predict", response_model=BatchPredictionOutput)
# def batch_predict(batch: BatchInput):
#     """
#     Massaennustus usealle yritykselle.
#
#     Vaiheet:
#         1. Muunna kaikki inputit DataFrameksi
#         2. Tee ennustukset kerralla (tehokkaampi kuin yksi kerrallaan)
#         3. Mittaa käsittelyaika: time.perf_counter()
#         4. Palauta BatchPredictionOutput
#     """
#     raise NotImplementedError("Toteuta tämä funktio!")


# TODO: Toteuta GET /model/info
# @app.get("/model/info", response_model=ModelInfo)
# def model_info():
#     """
#     Palauttaa nykyisen mallin metadata.
#
#     Vaiheet:
#         1. Hae mallin versio, koulutusmetriikat, featuret
#         2. Hae MLflowista: run metadata
#         3. Palauta ModelInfo
#     """
#     raise NotImplementedError("Toteuta tämä funktio!")


# TODO: Toteuta GET /health
# @app.get("/health", response_model=HealthResponse)
# def health_check():
#     """
#     Terveystarkistus (Docker HEALTHCHECK, load balancer).
#
#     Vaiheet:
#         1. Tarkista onko malli ladattu
#         2. Palauta status: "healthy" (malli ladattu) tai "degraded" (vain baseline)
#     """
#     raise NotImplementedError("Toteuta tämä funktio!")
