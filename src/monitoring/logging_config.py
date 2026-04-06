"""
VAIHE 6 - Tehtävä 6.2: Structured Logging
=============================================

TEHTÄVÄT:
---------

6.2 - Structured logging:
  - Korvaa print-lauseet structlog-pohjaisella loggauksella
  - JSON-muotoinen loki tuotantoon
  - Konsoli-muotoinen loki kehitykseen

OPPIMISAIHEET:
--------------
- structlog: strukturoitu loggaus
- JSON-lokit: koneellisesti luettavat lokit
- Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
- Context binding: logger.bind(request_id=..., user=...)
- Processors: timestamper, add_log_level, JSONRenderer

VIHJEITÄ:
---------
- import structlog
- structlog.configure(processors=[...])
- logger = structlog.get_logger()
- logger.info("event_name", key="value", another_key=42)
- Development: ConsoleRenderer (värilliset lokit)
- Production: JSONRenderer (koneellisesti luettavat)
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent.parent


def configure_logging(environment: str = "development"):
    """
    Konfiguroi structlog sovellukselle.

    Args:
        environment: "development" tai "production"

    TODO:
        1. Importtaa structlog
        2. Määrittele processors-lista:
           - structlog.contextvars.merge_contextvars
           - structlog.processors.add_log_level
           - structlog.processors.TimeStamper(fmt="iso")
           - structlog.processors.StackInfoRenderer()
           - structlog.processors.format_exc_info
        3. Jos development:
           - Lisää structlog.dev.ConsoleRenderer()
        4. Jos production:
           - Lisää structlog.processors.JSONRenderer()
        5. Kutsu structlog.configure(processors=..., ...)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def get_logger(module_name: str = None):
    """
    Palauttaa konfiguroitu logger.

    TODO:
        1. Kutsu structlog.get_logger()
        2. Jos module_name annettu: logger.bind(module=module_name)
        3. Palauta logger
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def log_prediction(logger, business_id: str, ml_score: float, risk_band: str, latency_ms: float):
    """
    Loggaa ennustuksen strukturoidusti.

    TODO:
        1. logger.info(
               "prediction_made",
               business_id=business_id,
               ml_score=ml_score,
               risk_band=risk_band,
               latency_ms=latency_ms,
           )
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def log_pipeline_step(logger, step_name: str, status: str, duration_seconds: float, details: dict = None):
    """
    Loggaa pipeline-stepin.

    TODO:
        1. logger.info(
               "pipeline_step",
               step=step_name,
               status=status,
               duration_s=duration_seconds,
               **details or {},
           )
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def log_drift_event(logger, drift_type: str, drift_detected: bool, drift_score: float, features: list[str] = None):
    """
    Loggaa drift-tapahtuman.

    TODO:
        1. Valitse log level: WARNING jos drift_detected, INFO muuten
        2. logger.warning/info(
               "drift_detected" tai "drift_check_passed",
               drift_type=drift_type,
               drift_score=drift_score,
               affected_features=features,
           )
    """
    raise NotImplementedError("Toteuta tämä funktio!")
