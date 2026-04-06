"""
Testit: Model Development (Vaihe 2-3)
=======================================

TEHTÄVÄ:
  - Kirjoita testit mallien koulutukselle, evaluoinnille ja rekisteröinnille
  - Testaa mallin perusominaisuudet ja MLflow-integraatio

VIHJEITÄ:
  - Käytä pientä testidataa (nopeuttaa testejä)
  - Mockaa MLflow-kutsut yksikkötesteissä
  - Tarkista mallin perusominaisuudet: predict, predict_proba, score
"""

import pytest
import pandas as pd
import numpy as np


class TestModelCreation:
    """Testit mallien luomiselle."""

    def test_create_baseline_returns_model(self):
        """
        TODO:
            1. Kutsu create_baseline_model()
            2. Assertoi: palautetulla objektilla on fit() ja predict() -metodit
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_create_candidate_models_returns_dict(self):
        """
        TODO:
            1. Kutsu create_candidate_models()
            2. Assertoi: tulos on dict
            3. Assertoi: vähintään 3 mallia
            4. Assertoi: jokaisella mallilla on fit() ja predict()
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_create_full_pipeline_chains_correctly(self, sample_feature_matrix):
        """
        TODO:
            1. Luo pipeline create_full_pipeline():lla
            2. Assertoi: pipeline sisältää "preprocessor" ja "model" stepit
            3. Fittaa pienellä datalla
            4. Assertoi: ei kaadu
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestModelTraining:
    """Testit mallin koulutukselle."""

    def test_model_fits_without_error(self, sample_feature_matrix):
        """
        TODO:
            1. Luo malli ja pipeline
            2. Fittaa sample_feature_matrix:lla
            3. Assertoi: ei erroria
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_model_predicts_correct_shape(self, sample_feature_matrix):
        """
        TODO:
            1. Fittaa malli
            2. Tee ennusteet: pipeline.predict(X_test)
            3. Assertoi: ennusteiden määrä == X_test rivimäärä
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_model_beats_baseline(self, sample_feature_matrix):
        """
        TODO:
            1. Kouluta baseline ja vähintään yksi "oikea" malli
            2. Evaluoi molemmat samalla datalla
            3. Assertoi: oikea malli on parempi kuin baseline
               (tämä voi epäonnistua hyvin pienellä datalla - se on ok)
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestModelEvaluation:
    """Testit mallin evaluoinnille."""

    def test_cross_validate_returns_metrics(self, sample_feature_matrix):
        """
        TODO:
            1. Luo pipeline ja cross-validoi
            2. Assertoi: tuloksessa on odotetut metriikat
            3. Assertoi: metriikat ovat järkevällä arvoalueella (0-1)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_evaluate_on_test_set_returns_dict(self, sample_feature_matrix):
        """
        TODO:
            1. Fittaa malli, evaluoi test-setillä
            2. Assertoi: tulos on dict
            3. Assertoi: sisältää odotetut avaimet
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_compare_models_returns_dataframe(self):
        """
        TODO:
            1. Luo esimerkki results-dict
            2. Kutsu compare_models()
            3. Assertoi: tulos on DataFrame
            4. Assertoi: rivejä == mallien määrä
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestModelValidation:
    """Testit model_validation.py -moduulille (Vaihe 4)."""

    def test_quality_thresholds_defined(self):
        """
        TODO:
            1. Kutsu define_quality_thresholds()
            2. Assertoi: sisältää min_pr_auc, min_roc_auc, max_pr_auc_drop
            3. Assertoi: arvot ovat järkeviä (0 < threshold < 1)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_new_model_approved_when_better(self):
        """
        TODO:
            1. Luo new_metrics = {"pr_auc": 0.45, "roc_auc": 0.85}
            2. Luo production_metrics = {"pr_auc": 0.40, "roc_auc": 0.80}
            3. Kutsu compare_with_production()
            4. Assertoi: is_approved == True
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_new_model_rejected_when_worse(self):
        """
        TODO:
            1. Luo new_metrics = {"pr_auc": 0.15, "roc_auc": 0.55}
            2. Luo production_metrics = {"pr_auc": 0.40, "roc_auc": 0.80}
            3. Kutsu compare_with_production()
            4. Assertoi: is_approved == False
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_first_model_always_approved(self):
        """
        TODO:
            1. Kutsu compare_with_production(new_metrics, production_metrics=None)
            2. Assertoi: is_approved == True (ensimmäinen malli hyväksytään aina)
        """
        raise NotImplementedError("Toteuta tämä testi!")
