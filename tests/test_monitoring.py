"""
Testit: Monitoring (Vaihe 6)
==============================

TEHTÄVÄ:
  - Kirjoita testit drift-monitoroinnille ja loggaukselle

VIHJEITÄ:
  - Testaa drift-tunnistus tunnetuilla jakaumilla
  - Testaa alert-logiikka
  - Testaa retraining-triggerin päätöslogiikka
"""

import pytest
import pandas as pd
import numpy as np


class TestDriftDetection:
    """Testit drift.py -moduulille."""

    def test_no_drift_with_same_data(self, sample_company_data):
        """
        TODO:
            1. Käytä samaa dataa reference ja current -datana
            2. Kutsu generate_data_drift_report()
            3. Assertoi: drift_detected == False
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_drift_detected_with_shifted_data(self, sample_company_data):
        """
        TODO:
            1. Luo current_data jossa numeeristen sarakkeiden arvot siirretty
               (esim. kerrottu 10:llä)
            2. Kutsu generate_data_drift_report()
            3. Assertoi: drift_detected == True
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_drift_threshold_check_triggers_alert(self):
        """
        TODO:
            1. Luo drift_results jossa drift_share > 0.3
            2. Kutsu check_drift_thresholds()
            3. Assertoi: palauttaa True (hälytys tarvitaan)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_drift_threshold_check_no_alert(self):
        """
        TODO:
            1. Luo drift_results jossa drift_share < 0.1
            2. Kutsu check_drift_thresholds()
            3. Assertoi: palauttaa False (ei hälytystä)
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestRetraining:
    """Testit retraining.py -moduulille."""

    def test_retraining_triggered_on_drift(self):
        """
        TODO:
            1. Simuloi tilanne jossa drift havaittu
            2. Kutsu check_retraining_trigger()
            3. Assertoi: should_retrain == True
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_champion_challenger_promotes_better_model(self):
        """
        TODO:
            1. Luo new_metrics jossa PR-AUC parempi kuin production
            2. Kutsu champion_challenger_comparison()
            3. Assertoi: decision == "promote"
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_champion_challenger_rejects_worse_model(self):
        """
        TODO:
            1. Luo new_metrics jossa PR-AUC huonompi
            2. Kutsu champion_challenger_comparison()
            3. Assertoi: decision == "reject"
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestStructuredLogging:
    """Testit logging_config.py -moduulille."""

    def test_logger_creation(self):
        """
        TODO:
            1. Kutsu configure_logging("development")
            2. Kutsu get_logger("test_module")
            3. Assertoi: logger ei ole None
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_log_prediction_format(self):
        """
        TODO:
            1. Konfiguroi logging JSON-muotoon (production)
            2. Loggaa ennustus: log_prediction(...)
            3. Assertoi: loki sisältää odotetut kentät
               (business_id, ml_score, risk_band, latency_ms)
            4. Vinkki: käytä structlog testing utiliteja tai StringIO
        """
        raise NotImplementedError("Toteuta tämä testi!")
