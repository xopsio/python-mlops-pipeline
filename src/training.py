"""
VAIHE 3 - Tehtävä 3.1: MLflow-integraatio
===========================================

TEHTÄVÄT:
---------

3.1 - MLflow-integraatio:
  - Asenna MLflow: pip install mlflow
  - Konfiguroi local tracking (mlruns/ -kansio)
  - Loggaa kaikki kokeet MLflowiin:
    * Parametrit: mlflow.log_param()
    * Metriikat: mlflow.log_metric()
    * Artefaktit: mlflow.log_artifact() (kuvaajat, confusion matrix)
    * Malli: mlflow.sklearn.log_model()

3.3 - Model registry:
  - Rekisteröi paras malli MLflow Model Registryyn
  - Dokumentoi mallin metadata
  - Luo ensimmäinen "Production"-versio

OPPIMISAIHEET:
--------------
- MLflow Tracking: parametrit, metriikat, artefaktit
- MLflow UI: kokeiden vertailu (mlflow ui)
- MLflow Models: mallin tallennus ja lataus
- MLflow Model Registry: versiointi, staging, production
- Model signature: input/output -skeeman dokumentointi

VIHJEITÄ:
---------
- mlflow.set_experiment("market-intel-closure-risk")
- mlflow.start_run() kontekstinhallinta (with-lause)
- mlflow.sklearn.log_model(model, "model", signature=signature)
- mlflow.log_artifact("reports/confusion_matrix.png")
- Käynnistä UI: mlflow ui --port 5000

PARANNUS — REFAKTOROINTIHARJOITUS:
  Kun olet toteuttanut model.py:n (Vaihe 2), tämä tiedosto EI kopioi
  koulutuskoodia uudelleen. Sen sijaan:
    1. Importtaa model.py:n funktiot:
       from src.model import create_candidate_models, create_full_pipeline, evaluate_on_test_set
    2. Lisää VAIN MLflow-wrapperi niiden ympärille
    3. Näin vältät koodin duplikaatiota (DRY-periaate)
  Tämä simuloi oikeaa tilannetta: ensin teet jotain "quick and dirty",
  sitten refaktoroit sen puhtaaksi kun ymmärrät paremmin.

PARANNUS — KONFIGURAATIO:
  Käytä config.py:n asetuksia:
    from src.config import get_settings
    settings = get_settings()
    mlflow.set_tracking_uri(settings.mlflow_tracking_uri)
    mlflow.set_experiment(settings.mlflow_experiment_name)
"""

import pandas as pd
import numpy as np
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent
EXPERIMENT_NAME = "market-intel-closure-risk"


def setup_mlflow():
    """
    Konfiguroi MLflow tracking.

    TODO:
        1. Importtaa mlflow
        2. Aseta tracking URI (local: mlruns/ -kansio)
        3. Aseta experiment: mlflow.set_experiment(EXPERIMENT_NAME)
        4. Palauta experiment ID
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def log_data_info(X_train, X_test, y_train, y_test):
    """
    Loggaa datan tiedot MLflowiin.

    TODO:
        1. Loggaa parametreina:
           - training_samples: len(X_train)
           - test_samples: len(X_test)
           - n_features: X_train.shape[1]
           - target_classes: y_train.nunique() (jos luokittelu)
        2. Loggaa class distribution artefaktina
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def train_and_log_model(
    model_name: str,
    model,
    X_train,
    y_train,
    X_test,
    y_test,
    numeric_features: list[str],
    categorical_features: list[str],
) -> dict:
    """
    Kouluttaa mallin ja loggaa kaiken MLflowiin.

    TODO:
        1. Aloita MLflow run: with mlflow.start_run(run_name=model_name):
        2. Loggaa mallin parametrit: mlflow.log_params(model.get_params())
        3. Luo preprocessing pipeline (features.py:stä)
        4. Kouluta malli: pipeline.fit(X_train, y_train)
        5. Evaluoi test-setillä
        6. Loggaa metriikat: mlflow.log_metric("pr_auc", score)
        7. Loggaa confusion matrix -kuva artefaktina
        8. Loggaa feature importance -kuva artefaktina
        9. Loggaa malli: mlflow.sklearn.log_model()
        10. Määrittele model signature: mlflow.models.infer_signature()
        11. Palauta tulokset dict-muodossa
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def train_all_models(X_train, X_test, y_train, y_test) -> dict:
    """
    Kouluttaa kaikki kandidaattimallit ja loggaa MLflowiin.

    TODO:
        1. Luo kandidaattimallit (model.py:stä)
        2. Iteroi mallien yli
        3. Kutsu train_and_log_model() jokaiselle
        4. Kerää tulokset
        5. Palauta vertailutaulukko
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def register_best_model(run_id: str, model_name: str = "market-intel-closure-risk"):
    """
    Rekisteröi parhaan mallin MLflow Model Registryyn.

    TODO:
        1. Käytä mlflow.register_model()
        2. URI-muoto: f"runs:/{run_id}/model"
        3. Aseta mallin kuvaus ja tagit
        4. Siirrä malli "Production"-vaiheeseen (jos haluat):
           - client = mlflow.tracking.MlflowClient()
           - client.transition_model_version_stage(...)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Setup MLflow
        2. Lataa feature-matriisi
        3. Jaa data train/test
        4. Loggaa datan tiedot
        5. Kouluta ja loggaa kaikki mallit
        6. Tulosta vertailutaulukko
        7. Rekisteröi paras malli
        8. Tulosta: "Käynnistä MLflow UI: mlflow ui --port 5000"
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
