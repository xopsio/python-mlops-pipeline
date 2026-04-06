"""
Testit: Feature Engineering (Vaihe 2)
=======================================

TEHTÄVÄ:
  - Kirjoita testit feature pipeline -funktioille
  - Testaa feature-laskenta, preprocessing pipeline, ja feature-matriisi

VIHJEITÄ:
  - Testaa jokainen feature-funktio erikseen
  - Tarkista edge caset: nolla-arvot, puuttuvat arvot, äärimmäiset arvot
  - Tarkista ColumnTransformerin output-muoto
"""

import pytest
import pandas as pd
import numpy as np


class TestFeatureCalculations:
    """Testit yksittäisille feature-funktioille."""

    def test_company_age_positive(self, sample_company_data):
        """
        TODO:
            1. Kutsu calculate_company_age(sample_company_data)
            2. Assertoi: kaikki arvot >= 0
            3. Assertoi: palautteen tyyppi on pd.Series
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_company_age_handles_missing_dates(self):
        """
        TODO:
            1. Luo DataFrame jossa registration_date on NaT (puuttuva)
            2. Kutsu calculate_company_age()
            3. Assertoi: ei kaadu, puuttuva päivämäärä -> NaN ikä
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_industry_features_groupby(self, sample_company_data):
        """
        TODO:
            1. Kutsu calculate_industry_features(sample_company_data)
            2. Assertoi: tuloksessa on odotetut sarakkeet (esim. industry_company_count)
            3. Assertoi: rivimäärä ei muuttunut
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_ratio_features_no_division_by_zero(self):
        """
        TODO:
            1. Luo DataFrame jossa on nolla-arvoja (revenue=0, age=0)
            2. Kutsu calculate_ratio_features()
            3. Assertoi: ei inf-arvoja tuloksessa
            4. Assertoi: nollalla jako tuottaa NaN, ei virhettä
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_ratio_features_correct_calculation(self):
        """
        TODO:
            1. Luo DataFrame tunnetuilla arvoilla (employee=10, revenue=1000)
            2. Kutsu calculate_ratio_features()
            3. Assertoi: suhde = 10/1000 = 0.01
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestFeatureMatrix:
    """Testit feature-matriisin rakentamiselle."""

    def test_build_feature_matrix_no_nans(self, sample_company_data, sample_industry_data):
        """
        TODO:
            1. Kutsu build_feature_matrix(sample_company_data, sample_industry_data)
            2. Assertoi: ei NaN-arvoja (feature-matriisi pitää olla täydellinen)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_build_feature_matrix_no_target_column(self, sample_company_data, sample_industry_data):
        """
        TODO:
            1. Kutsu build_feature_matrix()
            2. Assertoi: target-sarake EI ole mukana feature-matriisissa
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_build_feature_matrix_correct_columns(self, sample_company_data, sample_industry_data):
        """
        TODO:
            1. Kutsu build_feature_matrix()
            2. Assertoi: kaikki odotetut sarakkeet ovat läsnä
            3. Assertoi: ei ylimääräisiä sarakkeita (raaka-ID:t, nimet poistettu)
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestPreprocessingPipeline:
    """Testit scikit-learn preprocessing pipelinelle."""

    def test_pipeline_fits_and_transforms(self, sample_feature_matrix):
        """
        TODO:
            1. Luo preprocessing pipeline (create_preprocessing_pipeline)
            2. Fittaa ja transformoi: pipeline.fit_transform(X)
            3. Assertoi: tulos on numpy array
            4. Assertoi: tulosmatriisin rivimäärä == input rivimäärä
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_pipeline_handles_unknown_categories(self):
        """
        TODO:
            1. Fittaa pipeline train-datalla
            2. Transformoi test-datalla jossa uusi kategorinen arvo
            3. Assertoi: ei kaadu (handle_unknown="ignore")
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_pipeline_numeric_scaling(self):
        """
        TODO:
            1. Fittaa pipeline datalla
            2. Tarkista: numeeriset featuret skaalattu (mean≈0, std≈1)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_define_feature_lists_no_overlap(self):
        """
        TODO:
            1. Kutsu define_feature_lists()
            2. Assertoi: numeric ja categorical listat eivät sisällä samoja sarakkeita
        """
        raise NotImplementedError("Toteuta tämä testi!")
