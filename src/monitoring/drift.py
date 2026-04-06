"""
VAIHE 6 - Tehtävä 6.1: Drift-monitorointi
============================================

TEHTÄVÄT:
---------

6.1 - Drift-monitorointi:
  - Toteuta Evidently AI -raportteja: data drift, target drift, model performance
  - Ajasta viikoittainen drift-raportti
  - Konfiguroi hälytykset (esim. Slack webhook) kun drift ylittää kynnysarvon

OPPIMISAIHEET:
--------------
- Data drift: feature-jakaumien muutokset ajan myötä
- Concept drift: mallin suorituskyvyn lasku (input-output -suhde muuttuu)
- Evidently AI: Report, ColumnDriftMetric, DataDriftPreset
- Reference data vs current data -vertailu
- Hälytykset: milloin drift on merkittävä?

VIHJEITÄ:
---------
- from evidently.report import Report
- from evidently.metric_preset import DataDriftPreset, TargetDriftPreset
- report = Report(metrics=[DataDriftPreset()])
- report.run(reference_data=ref_df, current_data=curr_df)
- report.save_html("reports/drift_report.html")
- Drift score: 0-1, tyypillisesti > 0.1 on merkittävä
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime


PROJECT_ROOT = Path(__file__).parent.parent.parent
REPORTS_DIR = PROJECT_ROOT / "reports"


def load_reference_data() -> pd.DataFrame:
    """
    Lataa reference-datan (koulutusdata).

    TODO:
        1. Lataa alkuperäinen koulutusdata (data/processed/)
        2. Tai lataa erikseen tallennettu reference dataset
        3. Palauta DataFrame
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def load_current_data() -> pd.DataFrame:
    """
    Lataa viimeisin tuotantodata.

    TODO:
        1. Lataa viimeisin prosessoitu data
        2. Tai kerää viimeisimmät API-ennustukset lokista
        3. Palauta DataFrame samassa formaatissa kuin reference
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def generate_data_drift_report(
    reference_data: pd.DataFrame,
    current_data: pd.DataFrame,
    output_path: Path = None,
) -> dict:
    """
    Generoi data drift -raportti Evidently AI:lla.

    Returns:
        dict: Drift-tulokset (drift_detected, drift_score, per-feature tulokset)

    TODO:
        1. Luo Report: Report(metrics=[DataDriftPreset()])
        2. Aja raportti: report.run(reference_data=..., current_data=...)
        3. Tallenna HTML: report.save_html(output_path)
        4. Parsii tulokset: report.as_dict()
        5. Palauta yhteenveto: {
               "drift_detected": bool,
               "drift_share": float,  # osuus driftanneista featureista
               "feature_drifts": {feature: {"drift": bool, "score": float}, ...}
           }
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def generate_target_drift_report(
    reference_data: pd.DataFrame,
    current_data: pd.DataFrame,
    target_column: str,
    output_path: Path = None,
) -> dict:
    """
    Generoi target drift -raportti.

    TODO:
        1. Luo Report: Report(metrics=[TargetDriftPreset()])
        2. Aja ja tallenna
        3. Parsii tulokset
        4. Palauta yhteenveto
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def generate_model_performance_report(
    reference_data: pd.DataFrame,
    current_data: pd.DataFrame,
    target_column: str,
    prediction_column: str,
    output_path: Path = None,
) -> dict:
    """
    Generoi mallin suorituskykyraportti.

    TODO:
        1. Vertaa mallin metriikoita reference vs current datalla
        2. Käytä Evidently ClassificationPreset tai RegressionPreset
        3. Tunnista suorituskyvyn lasku
        4. Palauta yhteenveto
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def check_drift_thresholds(drift_results: dict, thresholds: dict = None) -> bool:
    """
    Tarkistaa ylittääkö drift kynnysarvot.

    Returns:
        bool: True jos hälytys pitää lähettää

    TODO:
        1. Oletuskynnysarvot:
           - drift_share > 0.3 (yli 30% featureista driftannut)
           - yksittäisen featuren drift_score > 0.1
        2. Vertaa tuloksia kynnysarvoihin
        3. Palauta True jos yksikin kynnysarvo ylittyy
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def send_alert(message: str, alert_type: str = "warning"):
    """
    Lähettää hälytyksen (esim. Slack webhook).

    TODO:
        1. Muodosta hälytysviesti:
           - Aikaleima
           - Drift-tyyppi ja vakavuus
           - Driftanneet featuret
           - Suositeltu toimenpide
        2. Lähetä Slack webhookiin: requests.post(webhook_url, json={"text": message})
        3. Tai kirjoita lokiin / tallenna tiedostoon (yksinkertaisempi vaihtoehto)
        4. Käytä ympäristömuuttujaa: os.environ.get("SLACK_WEBHOOK_URL")
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def run_weekly_drift_check():
    """
    Suorittaa viikoittaisen drift-tarkistuksen.

    TODO:
        1. Lataa reference ja current data
        2. Generoi data drift -raportti
        3. Generoi target drift -raportti (jos target saatavilla)
        4. Tarkista kynnysarvot
        5. Lähetä hälytys jos tarpeen
        6. Loggaa tulokset MLflowiin
        7. Tallenna raportit reports/ -kansioon aikaleimalla
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Suorita drift-tarkistus: run_weekly_drift_check()
        2. Tulosta yhteenveto
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
