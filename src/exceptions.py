"""
PARANNUS: Custom Exception -luokat
=====================================

OPPIMISAIHEET:
--------------
- Custom exceptions vs yleiset Exception-luokat
- Exception hierarchy: BaseException -> Exception -> omat luokat
- Kontekstuaalinen virhetieto: mitä yritettiin, mikä meni pieleen, mitä tehdä
- Exception chaining: raise NewError() from original_error
- Logging + exceptions: loggaa virhe, sitten raise

MIKSI TÄMÄ ON TÄRKEÄÄ:
- Generic "Exception" ei kerro mitä meni pieleen
- Custom exceptiot mahdollistavat tarkan virheenkäsittelyn (except SpecificError)
- Tuotannossa tarvitset eri toimenpiteitä eri virhetyypeille:
  * API timeout -> retry
  * Validation error -> hylkää data, lähetä hälytys
  * Model error -> käytä fallback-mallia

VIHJEITÄ:
---------
- class MyError(Exception): pass -> yksinkertaisin muoto
- Lisää __init__ jos haluat lisäkontekstia
- Käytä hierarkiaa: MarketIntelError -> DataError -> APIError
- except APIError as e: logger.error("API failed", error=str(e))
"""


# --- Base Exception ---

class MarketIntelError(Exception):
    """
    Kaikkien Market Intelligence -virheiden kantaluokka.

    TODO:
        1. Toteuta __init__(self, message: str, details: dict = None)
        2. Tallenna message ja details instanssimuuttujiksi
        3. Kutsu super().__init__(message)
        4. Lisää __str__ joka palauttaa selkeän virheilmoituksen
    """
    pass


# --- Data Errors ---

class DataError(MarketIntelError):
    """Datan käsittelyyn liittyvät virheet."""
    pass


class APIError(DataError):
    """
    Ulkoisen API:n virhe.

    TODO:
        1. Lisää kentät:
           - url: str (mikä endpoint epäonnistui)
           - status_code: int | None (HTTP-vastauskoodi)
           - retry_count: int (monesko yritys)
        2. Esimerkki:
           raise APIError(
               "PRH API timeout",
               url="https://avoindata.prh.fi/...",
               status_code=None,
               retry_count=3,
           )
    """
    pass


class APITimeoutError(APIError):
    """API-kutsu aikakatkaistiin."""
    pass


class APIRateLimitError(APIError):
    """API:n rate limit ylitetty (HTTP 429)."""
    pass


class DataValidationError(DataError):
    """
    Datan validointi epäonnistui.

    TODO:
        1. Lisää kentät:
           - failed_checks: list[str] (mitkä tarkistukset epäonnistuivat)
           - row_count: int (montako riviä hylättiin)
           - schema_name: str (minkä skeeman validointi epäonnistui)
        2. Esimerkki:
           raise DataValidationError(
               "Company data validation failed",
               failed_checks=["business_id format", "revenue > 0"],
               row_count=15,
               schema_name="raw_company_schema",
           )
    """
    pass


class DataFreshnessError(DataError):
    """Data on liian vanhaa."""
    pass


class DataSchemaError(DataError):
    """Datan skeema ei vastaa odotettua (sarakkeet puuttuvat, väärät tyypit)."""
    pass


# --- Feature Errors ---

class FeatureError(MarketIntelError):
    """Feature engineeringiin liittyvät virheet."""
    pass


class FeatureCalculationError(FeatureError):
    """
    Yksittäisen featuren laskenta epäonnistui.

    TODO:
        1. Lisää kenttä: feature_name: str
        2. Esimerkki:
           raise FeatureCalculationError(
               "Division by zero in ratio calculation",
               feature_name="employee_revenue_ratio",
           )
    """
    pass


# --- Model Errors ---

class ModelError(MarketIntelError):
    """Malliin liittyvät virheet."""
    pass


class ModelNotFoundError(ModelError):
    """
    Mallia ei löydy (MLflow registry, tiedosto).

    TODO:
        1. Lisää kentät: model_name: str, model_version: str | None
    """
    pass


class ModelLoadError(ModelError):
    """Mallin lataus epäonnistui."""
    pass


class ModelPredictionError(ModelError):
    """
    Ennustus epäonnistui.

    TODO:
        1. Lisää kentät:
           - input_data: dict (mikä input aiheutti virheen)
           - model_version: str
    """
    pass


class ModelValidationError(ModelError):
    """
    Malli ei läpäissyt validation gatea.

    TODO:
        1. Lisää kentät:
           - metrics: dict (mallin metriikat)
           - thresholds: dict (kynnysarvot joita ei saavutettu)
           - reason: str
    """
    pass


# --- Pipeline Errors ---

class PipelineError(MarketIntelError):
    """Pipeline-suoritukseen liittyvät virheet."""
    pass


class PipelineStepError(PipelineError):
    """
    Yksittäinen pipeline-step epäonnistui.

    TODO:
        1. Lisää kentät:
           - step_name: str (mikä step epäonnistui)
           - previous_steps: list[str] (mitkä stepit onnistuivat ennen)
    """
    pass


# --- Monitoring Errors ---

class MonitoringError(MarketIntelError):
    """Monitorointiin liittyvät virheet."""
    pass


class DriftDetectionError(MonitoringError):
    """Drift-tunnistus epäonnistui (ei itse drift, vaan tekninen virhe)."""
    pass


class AlertError(MonitoringError):
    """Hälytyksen lähettäminen epäonnistui."""
    pass


class RetrainingError(MarketIntelError):
    """Automaattinen uudelleenkoulutus epäonnistui."""
    pass


# --- Esimerkki käytöstä (oppimateriaali) ---
#
# PATTERN 1: Perus try/except
# try:
#     response = requests.get(url, timeout=10)
# except requests.exceptions.Timeout:
#     raise APITimeoutError(f"Timeout fetching {url}", url=url) from None
#
# PATTERN 2: Exception chaining (from-syntaksi)
# try:
#     df = pd.read_parquet(path)
# except FileNotFoundError as e:
#     raise DataError(f"Data file not found: {path}") from e
#
# PATTERN 3: Conditional handling
# try:
#     prediction = model.predict(features)
# except ModelPredictionError:
#     logger.warning("Primary model failed, using fallback")
#     prediction = fallback_model.predict(features)  # graceful degradation
#
# PATTERN 4: Validation error with context
# if not schema.validate(df):
#     raise DataValidationError(
#         "Validation failed",
#         failed_checks=schema.get_failures(),
#         row_count=len(df),
#     )
