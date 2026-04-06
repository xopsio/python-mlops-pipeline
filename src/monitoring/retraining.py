"""
VAIHE 6 - Tehtävä 6.3: Retraining Pipeline
==============================================

TEHTÄVÄT:
---------

6.3 - Automaattinen uudelleenkoulutus:
  - Toteuta automaattinen uudelleenkoulutus kun drift havaitaan
  - Champion/challenger -vertailu: uusi malli korvaa vanhan vain jos metriikat paranevat
  - Tallenna koko lineage: data versio → featuret → malli → evaluointi → deployment-päätös

OPPIMISAIHEET:
--------------
- Retraining triggers: scheduled, drift-based, performance-based
- Champion/challenger pattern
- Model lineage: jäljitettävyys datasta malliin
- Canary deployment / shadow deployment
- Rollback-strategiat

VIHJEITÄ:
---------
- Yhdistä drift.py + pipeline.py + model_validation.py
- MLflow: loggaa koko lineage (data version, feature version, model version)
- Päätöspuu: drift detected? → retrain → validate → deploy/reject
"""

import pandas as pd
from pathlib import Path
from datetime import datetime


PROJECT_ROOT = Path(__file__).parent.parent.parent


def check_retraining_trigger() -> dict:
    """
    Tarkistaa tarvitaanko uudelleenkoulutus.

    Returns:
        dict: {"should_retrain": bool, "reason": str, "trigger_type": str}

    TODO:
        1. Tarkista drift-tulokset (drift.py)
        2. Tarkista mallin suorituskyky (onko laskenut?)
        3. Tarkista onko uutta dataa saatavilla
        4. Tarkista aikapohjainen trigger (esim. kuukausi koulutuksesta)
        5. Palauta päätös ja syy
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def retrain_model(trigger_info: dict) -> dict:
    """
    Suorittaa mallin uudelleenkoulutuksen.

    Returns:
        dict: {"run_id": str, "metrics": dict, "data_version": str}

    TODO:
        1. Loggaa triggerin tiedot MLflowiin
        2. Hae uusin data (data_ingestion.py)
        3. Validoi data (validation.py)
        4. Rakenna featuret (features.py)
        5. Kouluta malli (training.py)
        6. Loggaa koko lineage:
           - data_version: mistä datasta koulutettu
           - feature_version: mitä featureita käytetty
           - trigger_type: miksi koulutettiin uudelleen
        7. Palauta tulokset
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def champion_challenger_comparison(
    new_run_id: str,
    new_metrics: dict,
) -> dict:
    """
    Vertaa uutta mallia (challenger) nykyiseen production-malliin (champion).

    Returns:
        dict: {"decision": "promote" | "reject", "reason": str, "comparison": dict}

    TODO:
        1. Hae production-mallin metriikat (model_validation.py)
        2. Vertaa uuden mallin metriikoita vanhoihin
        3. Käytä model_validation.py:n kynnysarvoja
        4. Päätä: promote vai reject?
        5. Loggaa vertailutulokset
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def promote_model(run_id: str):
    """
    Ylentää uuden mallin production-malliksi.

    TODO:
        1. Rekisteröi malli MLflow Model Registryyn
        2. Siirrä "Production"-vaiheeseen
        3. Arkistoi vanha production-malli ("Archived")
        4. Loggaa deployment-päätös
        5. Lähetä notifikaatio (Slack/email)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def reject_model(run_id: str, reason: str):
    """
    Hylkää uuden mallin.

    TODO:
        1. Loggaa hylkäyssyy MLflowiin
        2. Tagaa run: {"status": "rejected", "reason": reason}
        3. Säilytä malli vertailua varten (älä poista)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def save_lineage_record(record: dict):
    """
    Tallentaa lineage-tietueen.

    TODO:
        1. Tallenna JSON-tiedostoon: reports/lineage/
        2. Sisältö:
           - timestamp
           - trigger_type ja syy
           - data_version (mistä datasta koulutettu)
           - feature_list (mitä featureita käytetty)
           - model_run_id
           - metrics (koulutuksen tulokset)
           - decision (promote/reject)
           - production_model_version (ennen ja jälkeen)
        3. Loggaa myös MLflowiin artefaktina
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def run_retraining_pipeline():
    """
    Suorittaa koko retraining-pipelinen.

    TODO:
        1. Tarkista trigger: check_retraining_trigger()
        2. Jos should_retrain:
           a. Kouluta uusi malli: retrain_model()
           b. Vertaa champion/challenger: champion_challenger_comparison()
           c. Jos promote: promote_model()
           d. Jos reject: reject_model()
           e. Tallenna lineage: save_lineage_record()
        3. Jos ei: loggaa "No retraining needed"
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Suorita retraining pipeline
        2. Tulosta yhteenveto
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
