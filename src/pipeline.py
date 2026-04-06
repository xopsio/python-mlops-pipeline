"""
VAIHE 4 - Tehtävä 4.1: Prefect-pipeline
==========================================

TEHTÄVÄT:
---------

4.1 - Prefect-pipeline:
  - Määrittele taskit: ingest_data → validate_data → build_features → train_model → evaluate_model
  - Lisää retry-logiikka API-kutsuihin
  - Ajasta pipeline (schedule)

OPPIMISAIHEET:
--------------
- Prefect: @task, @flow -dekoraattorit
- DAG-ajattelu (Directed Acyclic Graph)
- Task-riippuvuudet ja retry-logiikka
- Scheduling: IntervalSchedule, CronSchedule
- Task state management: success, failed, retrying

VIHJEITÄ:
---------
- from prefect import task, flow
- @task(retries=3, retry_delay_seconds=60)
- @flow(name="market-intel-pipeline")
- Prefect UI: prefect server start
- prefect deployment build/apply ajastetulle suoritukselle
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent


def ingest_data_task():
    """
    Prefect task: Datan keräys.

    TODO:
        1. Dekoroi @task(retries=3, retry_delay_seconds=30)
        2. Kutsu data_ingestion.fetch_companies_batch()
        3. Kutsu data_ingestion.fetch_industry_statistics()
        4. Tallenna raakadata
        5. Palauta tiedostopolut
        6. Lisää logging: montako yritystä haettiin, kauanko kesti
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def validate_data_task(raw_data_path):
    """
    Prefect task: Datan validointi.

    TODO:
        1. Dekoroi @task
        2. Lataa raakadata
        3. Kutsu validation.validate_company_data()
        4. Jos validointi epäonnistuu -> raise Exception (pysäyttää pipelinen)
        5. Palauta validoitu data
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def build_features_task(validated_data):
    """
    Prefect task: Feature engineering.

    TODO:
        1. Dekoroi @task
        2. Kutsu features.build_feature_matrix()
        3. Tallenna feature-matriisi
        4. Palauta feature-matriisin polku
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def train_model_task(features_path):
    """
    Prefect task: Mallin koulutus.

    TODO:
        1. Dekoroi @task
        2. Lataa feature-matriisi
        3. Jaa train/test
        4. Kouluta malli (käytä training.py:n funktioita)
        5. Loggaa MLflowiin
        6. Palauta run_id ja metriikat
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def evaluate_model_task(run_id, metrics):
    """
    Prefect task: Mallin evaluointi ja rekisteröinti.

    TODO:
        1. Dekoroi @task
        2. Kutsu model_validation.compare_with_production()
        3. Jos uusi malli on parempi -> rekisteröi Model Registryyn
        4. Jos ei -> loggaa syy ja pidä vanha malli
        5. Palauta päätös ja perustelut
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def market_intel_pipeline():
    """
    Prefect flow: Koko ML-pipeline.

    TODO:
        1. Dekoroi @flow(name="market-intel-pipeline")
        2. Kutsu taskit järjestyksessä:
           raw_data = ingest_data_task()
           validated = validate_data_task(raw_data)
           features = build_features_task(validated)
           run_id, metrics = train_model_task(features)
           decision = evaluate_model_task(run_id, metrics)
        3. Loggaa pipeline-yhteenveto
        4. Palauta koko pipelinen tulokset
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def schedule_pipeline():
    """
    Ajastaa pipelinen suoritettavaksi säännöllisesti.

    TODO:
        1. Käytä Prefect Deployment:
           - prefect deployment build src/pipeline.py:market_intel_pipeline
           - Tai ohjelmallisesti: Deployment.build_from_flow()
        2. Aseta schedule: esim. viikoittain maanantaisin
        3. Deploy: prefect deployment apply
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Suorita pipeline kerran manuaalisesti: market_intel_pipeline()
        2. Tai ajasta: schedule_pipeline()
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
