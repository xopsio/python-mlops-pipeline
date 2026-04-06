"""
VAIHE 4 - Tehtävä 4.3: Model Validation Gate
===============================================

TEHTÄVÄT:
---------

4.3 - Model validation gate:
  - Toteuta automaattinen vertailu: uusi malli vs nykyinen production-malli
  - Määrittele kynnysarvot (esim. PR-AUC ei saa laskea > 2%)
  - Loggaa päätös ja perustelut

OPPIMISAIHEET:
--------------
- Champion/challenger -vertailu
- Regression-testaus malleille
- Threshold-pohjaiset laatuportit (quality gates)
- Model metadata ja lineage

VIHJEITÄ:
---------
- Lataa production-malli: mlflow.pyfunc.load_model("models:/market-intel-closure-risk/Production")
- Vertaa metriikoita: uusi vs vanha
- Määrittele selkeät säännöt: milloin uusi malli korvaa vanhan?
- Loggaa kaikki päätökset MLflowiin
"""

import pandas as pd
import numpy as np
from pathlib import Path
from dataclasses import dataclass


PROJECT_ROOT = Path(__file__).parent.parent


@dataclass
class ValidationResult:
    """
    Mallin validointituloksen tietorakenne.

    TODO:
        Täydennä kentät:
        - is_approved: bool - läpäisikö malli validoinnin?
        - reason: str - miksi hyväksyttiin/hylättiin?
        - new_metrics: dict - uuden mallin metriikat
        - production_metrics: dict - nykyisen production-mallin metriikat
        - threshold_checks: dict - kynnysarvojen tarkistustulokset
    """
    pass


def load_production_model():
    """
    Lataa nykyisen production-mallin MLflow Model Registrystä.

    TODO:
        1. Käytä mlflow.pyfunc.load_model("models:/market-intel-closure-risk/Production")
        2. Käsittele tilanne jossa production-mallia ei vielä ole
        3. Palauta malli tai None
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def get_production_metrics() -> dict | None:
    """
    Hakee nykyisen production-mallin metriikat MLflowista.

    TODO:
        1. Käytä MlflowClient():
           - client.get_model_version_by_alias("market-intel-closure-risk", "production")
           - client.get_run(run_id).data.metrics
        2. Palauta metriikat dict-muodossa
        3. Palauta None jos production-mallia ei ole
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def define_quality_thresholds() -> dict:
    """
    Määrittelee laatukynnysarvot mallin hyväksymiselle.

    Returns:
        dict: Kynnysarvot

    TODO:
        1. Määrittele absoluuttiset minimirajat:
           - min_pr_auc: 0.3 (malli ei saa olla huonompi kuin tämä)
           - min_roc_auc: 0.7
        2. Määrittele suhteelliset rajat (vs production):
           - max_pr_auc_drop: 0.02 (PR-AUC ei saa laskea yli 2%)
           - max_roc_auc_drop: 0.03
        3. Palauta dict
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def compare_with_production(
    new_metrics: dict,
    production_metrics: dict | None,
    thresholds: dict,
) -> ValidationResult:
    """
    Vertaa uutta mallia production-malliin.

    TODO:
        1. Jos production-mallia ei ole -> hyväksy automaattisesti (ensimmäinen malli)
        2. Tarkista absoluuttiset minimirajat
        3. Tarkista suhteelliset rajat (uusi vs vanha)
        4. Rakenna ValidationResult:
           - Listaa kaikki tarkistukset ja niiden tulokset
           - Päätä: hyväksytäänkö vai hylätäänkö?
           - Kirjaa perustelut
        5. Palauta ValidationResult
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def log_validation_decision(result: ValidationResult):
    """
    Loggaa validointipäätöksen MLflowiin.

    TODO:
        1. Loggaa parametreina: is_approved, reason
        2. Loggaa metriikat: uuden ja vanhan mallin erot
        3. Loggaa artefaktina: täydellinen validointiraportti (JSON)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def run_regression_tests(model, test_cases: list[dict]) -> bool:
    """
    Suorittaa regression-testit mallille.

    TODO:
        1. Määrittele joukko tunnettuja test caseja:
           - Input -> odotettu output (tai odotettu luokka)
        2. Aja malli test caseilla
        3. Tarkista: antaako malli järkeviä tuloksia?
        4. Palauta True jos kaikki testit läpäisevät
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Lataa uuden mallin metriikat (esim. viimeisimmästä MLflow runista)
        2. Hae production-mallin metriikat
        3. Määrittele kynnysarvot
        4. Suorita vertailu
        5. Loggaa päätös
        6. Tulosta tulos
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
