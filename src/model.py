"""
VAIHE 2 - Tehtävä 2.2 & 2.3: Ensimmäiset mallit ja evaluointi
===============================================================

TEHTÄVÄT:
---------

2.2 - Ensimmäinen malli:
  - Target: closed_within_24_months (binary classification)
    * 1 = yritys lopettaa 24 kk sisällä snapshot-ajankohdasta
    * 0 = yritys edelleen aktiivinen 24 kk kohdalla
    * Ks. docs/target_definition.md
  - Toteuta train/test split ja cross-validation
  - Vertaa vähintään 3 eri algoritmia (DummyClassifier, LogisticRegression, GradientBoosting)
  - Tallenna tulokset strukturoidusti

2.3 - Baseline-malli ja evaluointi:
  - Toteuta dummy baseline (DummyClassifier stratified)
  - Vertaa: DummyClassifier → LogisticRegression → GradientBoosting/XGBoost
  - Vertaa myös rule-based context_score -baselineen
  - Visualisoi: confusion matrix, feature importance, calibration

OPPIMISAIHEET:
--------------
- train_test_split: stratify-parametri (vino luokkajakauma!)
- cross_val_score: StratifiedKFold (säilyttää luokkajakauman)
- Luokittelumetriikat: PR-AUC, ROC-AUC, precision, recall, calibration (Brier)
- confusion_matrix, classification_report

VIHJEITÄ:
---------
- sklearn.model_selection: train_test_split, cross_val_score, StratifiedKFold
- sklearn.metrics: classification_report, confusion_matrix, roc_auc_score, average_precision_score
- sklearn.calibration: calibration_curve, brier_score_loss
- sklearn.dummy: DummyClassifier(strategy="stratified")
- Vertaa malleja: LogisticRegression, GradientBoosting, XGBoost/LightGBM
- Muista asettaa random_state toistettavuuden vuoksi
"""

import pandas as pd
import numpy as np
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent


def load_feature_matrix() -> tuple[pd.DataFrame, pd.Series]:
    """
    Lataa feature-matriisi ja target-muuttuja.

    Returns:
        Tuple: (X, y) - featuret ja target

    TODO:
        1. Lataa feature-matriisi data/processed/features.parquet
        2. Erota target-muuttuja (y) ja featuret (X)
        3. Palauta (X, y)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def split_data(X: pd.DataFrame, y: pd.Series, test_size: float = 0.2):
    """
    Jakaa datan train/test -osiin.

    TODO:
        1. Käytä train_test_split()
        2. Aseta random_state toistettavuuden vuoksi
        3. Jos luokittelu: käytä stratify=y
        4. Palauta X_train, X_test, y_train, y_test
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_baseline_model():
    """
    Luo baseline-malli vertailua varten.

    TODO:
        1. Jos luokittelu: DummyClassifier(strategy="most_frequent")
        2. Jos regressio: DummyRegressor(strategy="median")
        3. Palauta malli
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_candidate_models() -> dict:
    """
    Luo vähintään 3 kandidaattimallia vertailtavaksi.

    Returns:
        dict: {"mallin_nimi": malli_objekti, ...}

    TODO:
        1. Valitse vähintään 3 algoritmia, esim:
           - LogisticRegression / LinearRegression
           - RandomForestClassifier / RandomForestRegressor
           - GradientBoostingClassifier / GradientBoostingRegressor
        2. Aseta perusparametrit (n_estimators, random_state)
        3. Palauta dict
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_full_pipeline(model, numeric_features: list[str], categorical_features: list[str]):
    """
    Yhdistää preprocessing-pipelinen ja mallin.

    TODO:
        1. Importtaa create_preprocessing_pipeline features.py:stä
        2. Luo Pipeline: [("preprocessor", preprocessor), ("model", model)]
        3. Palauta Pipeline
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def cross_validate_model(pipeline, X, y, cv=5) -> dict:
    """
    Suorittaa cross-validoinnin ja palauttaa tulokset.

    TODO:
        1. Valitse CV-strategia: KFold tai StratifiedKFold
        2. Valitse metriikat (binary classification):
           - Ensisijaiset: average_precision (PR-AUC), roc_auc
           - Lisämetriikat: f1, precision, recall
        3. Käytä cross_val_score() tai cross_validate()
        4. Palauta tulokset dict-muodossa: {"metric": mean_score, ...}
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def evaluate_on_test_set(pipeline, X_test, y_test) -> dict:
    """
    Evaluoi malli test-setillä.

    TODO:
        1. Tee ennusteet: pipeline.predict(X_test)
        2. Laske metriikat:
           - Luokittelu: classification_report, confusion_matrix
           - Regressio: RMSE, MAE, R²
        3. Palauta tulokset dict-muodossa
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def plot_confusion_matrix(y_true, y_pred, labels=None):
    """
    Piirtää confusion matrixin.

    TODO:
        1. Käytä sklearn.metrics.ConfusionMatrixDisplay
        2. Tai tee manuaalisesti matplotlib + seaborn heatmapilla
        3. Tallenna kuva reports/ -kansioon
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def plot_feature_importance(pipeline, feature_names: list[str]):
    """
    Visualisoi feature importance.

    TODO:
        1. Hae feature importance mallista:
           - Tree-mallit: model.feature_importances_
           - Lineaariset: model.coef_
        2. Huom: OneHotEncoder muuttaa feature-nimet -> hae get_feature_names_out()
        3. Järjestä ja plottaa top-N tärkeintä featurea
        4. Tallenna kuva reports/ -kansioon
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def compare_models(results: dict[str, dict]) -> pd.DataFrame:
    """
    Vertaa kaikkien mallien tulokset taulukkona.

    TODO:
        1. Muunna results dict -> DataFrame
        2. Järjestä parhaan metrikan mukaan
        3. Tulosta taulukko
        4. Korosta paras malli
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    Suorittaa koko mallikehitysprosessin.

    TODO:
        1. Lataa feature-matriisi
        2. Jaa data train/test
        3. Luo baseline ja kandidaattimallit
        4. Cross-validoi kaikki mallit
        5. Evaluoi test-setillä
        6. Vertaa tulokset
        7. Visualisoi paras malli (confusion matrix, feature importance)
        8. Tallenna vertailutaulukko
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
