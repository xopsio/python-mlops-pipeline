"""
PARANNUS: Keskitetty konfiguraatio (pydantic-settings)
=======================================================

OPPIMISAIHEET:
--------------
- Ympäristömuuttujat vs kovakoodatut arvot
- pydantic-settings: BaseSettings, .env-tiedostot
- Ympäristökohtaiset konfiguraatiot: development / staging / production
- Secrets management: API-avaimet, webhook-URLit
- 12-Factor App -periaate: konfiguraatio ympäristömuuttujista

MIKSI TÄMÄ ON TÄRKEÄÄ:
- Kovakoodatut arvot (URL:t, polut, kynnysarvot) ovat #1 virhelähde tuotannossa
- Sama koodi pitää toimia dev-koneella, CI:ssä ja tuotannossa
- Salaisuuksia ei saa koskaan committaa Gitiin

VIHJEITÄ:
---------
- from pydantic_settings import BaseSettings
- class Settings(BaseSettings): model_config = SettingsConfigDict(env_file=".env")
- settings = Settings() -> lukee automaattisesti .env-tiedostosta
- Kenttien validointi: Field(ge=0, le=1), AnyHttpUrl, DirectoryPath
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent


class Settings:
    """
    Sovelluksen keskitetty konfiguraatio.

    TODO:
        1. Muuta tämä pydantic-settings BaseSettings-luokaksi:
           from pydantic_settings import BaseSettings, SettingsConfigDict

        2. Määrittele kentät ja oletusarvot:

        class Settings(BaseSettings):
            model_config = SettingsConfigDict(
                env_file=".env",
                env_file_encoding="utf-8",
                case_sensitive=False,
            )

            # --- Ympäristö ---
            environment: str = "development"  # development | staging | production

            # --- API-asetukset ---
            prh_api_base_url: str = "https://avoindata.prh.fi/opendata-ytj-api/v3"
            statfin_api_base_url: str = "https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin"
            api_timeout_seconds: int = 10
            api_max_retries: int = 3
            api_retry_delay_seconds: int = 5
            api_request_delay_seconds: float = 0.5  # Rate limiting

            # --- Data-polut ---
            data_raw_dir: Path = PROJECT_ROOT / "data" / "raw"
            data_processed_dir: Path = PROJECT_ROOT / "data" / "processed"
            models_dir: Path = PROJECT_ROOT / "models"
            reports_dir: Path = PROJECT_ROOT / "reports"

            # --- MLflow ---
            mlflow_tracking_uri: str = "mlruns"
            mlflow_experiment_name: str = "market-intel-closure-risk"
            mlflow_model_name: str = "market-intel-closure-risk"

            # --- Mallin asetukset ---
            test_size: float = 0.2
            random_state: int = 42
            cv_folds: int = 5

            # --- Model validation ---
            min_pr_auc_threshold: float = 0.3
            min_roc_auc_threshold: float = 0.7
            max_pr_auc_drop: float = 0.02
            max_roc_auc_drop: float = 0.03

            # --- Drift-monitorointi ---
            drift_share_threshold: float = 0.3
            drift_score_threshold: float = 0.1

            # --- Alerting ---
            slack_webhook_url: str | None = None
            alert_enabled: bool = False

            # --- FastAPI ---
            api_host: str = "0.0.0.0"
            api_port: int = 8000

            # --- Logging ---
            log_level: str = "INFO"
            log_format: str = "json"  # json | console
    """
    pass


def get_settings():
    """
    Palauttaa sovelluksen asetukset (singleton-pattern).

    TODO:
        1. Käytä functools.lru_cache() tai globaali muuttuja
        2. Palauta Settings()-instanssi
        3. Näin asetukset luetaan vain kerran

    Esimerkki:
        from functools import lru_cache

        @lru_cache
        def get_settings() -> Settings:
            return Settings()
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- .env-tiedoston esimerkki ---
# Luo .env-tiedosto projektin juureen:
#
# ENVIRONMENT=development
# LOG_LEVEL=DEBUG
# LOG_FORMAT=console
# MLFLOW_TRACKING_URI=mlruns
# SLACK_WEBHOOK_URL=https://hooks.slack.com/services/xxx/yyy/zzz
# ALERT_ENABLED=false
# API_TIMEOUT_SECONDS=15
