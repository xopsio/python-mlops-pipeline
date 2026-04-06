"""
Testit: FastAPI-palvelu (Vaihe 5)
====================================

TEHTÄVÄ:
  - Kirjoita testit API-endpointeille
  - Käytä FastAPI TestClient:iä

OPPIMISAIHEET:
  - FastAPI TestClient: HTTP-kutsujen simulointi ilman serveriä
  - Status codet: 200, 422 (validation error), 500
  - Response body -validointi
  - Mocking: mallin simulointi testeissä

VIHJEITÄ:
  - from fastapi.testclient import TestClient
  - client = TestClient(app)
  - response = client.post("/predict", json={...})
  - assert response.status_code == 200
"""

import pytest


class TestHealthEndpoint:
    """Testit GET /health -endpointille."""

    def test_health_returns_200(self):
        """
        TODO:
            1. Luo TestClient(app)
            2. response = client.get("/health")
            3. Assertoi: status_code == 200
            4. Assertoi: response.json()["status"] == "healthy"
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_health_includes_model_status(self):
        """
        TODO:
            1. Kutsu /health
            2. Assertoi: vastaus sisältää "model_loaded" -kentän
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestPredictEndpoint:
    """Testit POST /predict -endpointille."""

    def test_predict_valid_input(self, sample_prediction_input):
        """
        TODO:
            1. Mockaa malli (tai käytä oikeaa mallia jos saatavilla)
            2. response = client.post("/predict", json=sample_prediction_input)
            3. Assertoi: status_code == 200
            4. Assertoi: vastaus sisältää "ml_score", "baseline_context_score", "risk_band"
            5. Assertoi: ml_score on välillä 0-1
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_predict_invalid_business_id(self):
        """
        TODO:
            1. Lähetä pyyntö virheellisellä Y-tunnuksella
            2. Assertoi: status_code == 422 (Pydantic validation error)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_predict_missing_required_fields(self):
        """
        TODO:
            1. Lähetä pyyntö ilman pakollisia kenttiä
            2. Assertoi: status_code == 422
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_predict_optional_fields_nullable(self, sample_prediction_input):
        """
        TODO:
            1. Lähetä pyyntö ilman valinnaisia kenttiä (employee_count=None)
            2. Assertoi: status_code == 200 (ei kaadu)
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestBatchPredictEndpoint:
    """Testit POST /batch-predict -endpointille."""

    def test_batch_predict_multiple_companies(self, sample_prediction_input):
        """
        TODO:
            1. Luo batch: {"companies": [input1, input2, input3]}
            2. response = client.post("/batch-predict", json=batch)
            3. Assertoi: status_code == 200
            4. Assertoi: len(response.json()["predictions"]) == 3
            5. Assertoi: "processing_time_ms" on positiivinen
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_batch_predict_empty_list(self):
        """
        TODO:
            1. Lähetä tyhjä batch: {"companies": []}
            2. Assertoi: status_code == 200 tai 422 (päätä kumpi on oikein)
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestModelInfoEndpoint:
    """Testit GET /model/info -endpointille."""

    def test_model_info_returns_metadata(self):
        """
        TODO:
            1. response = client.get("/model/info")
            2. Assertoi: status_code == 200
            3. Assertoi: vastaus sisältää "model_name", "model_version", "metrics"
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestAPIErrorHandling:
    """Testit virheenkäsittelylle."""

    def test_invalid_endpoint_returns_404(self):
        """
        TODO:
            1. response = client.get("/nonexistent")
            2. Assertoi: status_code == 404
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_wrong_http_method_returns_405(self):
        """
        TODO:
            1. response = client.get("/predict")  (GET eikä POST)
            2. Assertoi: status_code == 405
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_malformed_json_returns_422(self):
        """
        TODO:
            1. Lähetä virheellinen JSON
            2. Assertoi: status_code == 422
        """
        raise NotImplementedError("Toteuta tämä testi!")
