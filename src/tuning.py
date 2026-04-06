"""
VAIHE 3 - Tehtävä 3.2: Systemaattinen hyperparameter tuning
=============================================================

TEHTÄVÄT:
---------

3.2 - Optuna-integraatio:
  - Integroi Optuna hyperparameter-optimointiin
  - Optimoi vähintään 2 mallia (esim. RandomForest + XGBoost)
  - Loggaa kaikki Optuna-trialit MLflowiin
  - Valitse paras malli tulosten perusteella

OPPIMISAIHEET:
--------------
- Grid search vs random search vs Bayesian optimization
- Optuna: study, trial, suggest_int/float/categorical
- Early stopping ja pruning (MedianPruner)
- Optuna + MLflow -integraatio

VIHJEITÄ:
---------
- optuna.create_study(direction="maximize") PR-AUC:lle
- trial.suggest_int("n_estimators", 50, 500)
- trial.suggest_float("learning_rate", 0.01, 0.3, log=True)
- trial.suggest_categorical("max_features", ["sqrt", "log2", None])
- optuna.visualization.plot_optimization_history(study)
- Muista: MLflow nested runs Optuna-trialeille
"""

import pandas as pd
import numpy as np
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent


def create_rf_objective(X_train, y_train, X_test, y_test, numeric_features, categorical_features):
    """
    Luo Optuna objective -funktio RandomForestille.

    Returns:
        Callable: objective-funktio jota Optuna kutsuu

    TODO:
        1. Määrittele objective(trial) -funktio
        2. Käytä trial.suggest_int() ja trial.suggest_categorical():
           - n_estimators: 50-500
           - max_depth: 3-20 tai None
           - min_samples_split: 2-20
           - min_samples_leaf: 1-10
           - max_features: "sqrt", "log2", None
        3. Luo Pipeline (preprocessing + RandomForest)
        4. Cross-validoi
        5. Loggaa MLflowiin (nested run)
        6. Palauta score (esim. mean PR-AUC)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_xgboost_objective(X_train, y_train, X_test, y_test, numeric_features, categorical_features):
    """
    Luo Optuna objective -funktio XGBoostille.

    Returns:
        Callable: objective-funktio

    TODO:
        1. Määrittele objective(trial) -funktio
        2. Käytä trial.suggest_int/float():
           - n_estimators: 50-500
           - max_depth: 3-15
           - learning_rate: 0.01-0.3 (log=True)
           - subsample: 0.5-1.0
           - colsample_bytree: 0.5-1.0
           - reg_alpha: 0.0-1.0
           - reg_lambda: 0.0-1.0
        3. Luo Pipeline (preprocessing + XGBClassifier)
        4. Cross-validoi
        5. Loggaa MLflowiin
        6. Palauta score
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def run_optimization(objective, n_trials: int = 50, study_name: str = "default"):
    """
    Suorittaa Optuna-optimoinnin.

    TODO:
        1. Luo study: optuna.create_study(direction="maximize", study_name=study_name)
        2. Lisää pruner: optuna.pruners.MedianPruner()
        3. Optimoi: study.optimize(objective, n_trials=n_trials)
        4. Tulosta parhaat parametrit: study.best_params
        5. Palauta study
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def visualize_optimization(study, output_dir: Path = None):
    """
    Visualisoi optimointitulokset.

    TODO:
        1. optuna.visualization.plot_optimization_history(study)
        2. optuna.visualization.plot_param_importances(study)
        3. optuna.visualization.plot_parallel_coordinate(study)
        4. Tallenna kuvat reports/ -kansioon
        5. Loggaa kuvat MLflow-artefakteina
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def select_best_model(studies: dict) -> dict:
    """
    Valitsee parhaan mallin kaikista optimoinneista.

    Args:
        studies: {"model_name": optuna.Study, ...}

    TODO:
        1. Vertaa eri studyjen parhaita tuloksia
        2. Valitse paras malli
        3. Palauta: {"model_name": ..., "best_params": ..., "best_score": ...}
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Lataa data ja jaa train/test
        2. Määrittele feature-listat
        3. Luo objective-funktiot (RF + XGBoost)
        4. Suorita optimoinnit MLflow-parent-runin alla
        5. Visualisoi tulokset
        6. Valitse paras malli
        7. Kouluta lopullinen malli parhailla parametreilla koko train-datalla
        8. Evaluoi test-setillä
        9. Rekisteröi MLflow Model Registryyn
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
