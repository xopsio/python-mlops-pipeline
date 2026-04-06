"""
PARANNUS: Load Testing — API:n suorituskykytestaus
====================================================

OPPIMISAIHEET:
--------------
- Load testing vs stress testing vs soak testing
- Locust: Python-pohjainen load testing -työkalu
- Metriikat: RPS (requests/second), latenssi (p50, p95, p99), error rate
- Miksi tärkeää: tuotannossa API:n pitää kestää useita samanaikaisia pyyntöjä

KÄYTTÖ:
  1. Asenna: pip install locust
  2. Aja: locust -f tests/test_load.py --host http://localhost:8000
  3. Avaa: http://localhost:8089
  4. Aseta: käyttäjämäärä (esim. 50), spawn rate (esim. 5/s)
  5. Seuraa: RPS, latenssi, error rate

TAVOITTEET (tuotantovaatimukset):
  - p95 latenssi < 200ms yksittäiselle ennusteelle
  - p99 latenssi < 500ms
  - Error rate < 0.1%
  - Kestää 50 samanaikaista käyttäjää

VIHJEITÄ:
---------
- from locust import HttpUser, task, between
- class MyUser(HttpUser): wait_time = between(1, 3)
- @task dekoraattori merkitsee tehtävän
- @task(3) = 3x todennäköisempi kuin @task(1)
"""


# TODO: Toteuta Locust-käyttäjäluokka
#
# from locust import HttpUser, task, between, tag
#
# class MarketIntelUser(HttpUser):
#     """Simuloi API:n käyttäjää."""
#
#     wait_time = between(0.5, 2.0)  # Odota 0.5-2s pyyntöjen välillä
#
#     # --- Terveystarkistus (kevyt, usein) ---
#     @task(1)
#     @tag("health")
#     def health_check(self):
#         """
#         TODO:
#             1. self.client.get("/health")
#             2. Tarkista: response.status_code == 200
#         """
#         pass
#
#     # --- Yksittäinen ennustus (yleisin käyttötapaus) ---
#     @task(5)
#     @tag("predict")
#     def single_predict(self):
#         """
#         TODO:
#             1. Luo satunnainen input (tai käytä kiinteää testidataa)
#             2. self.client.post("/predict", json=input_data)
#             3. Tarkista: response.status_code == 200
#             4. Tarkista: response.json()["ml_score"] >= 0
#         """
#         pass
#
#     # --- Batch-ennustus (raskas operaatio) ---
#     @task(2)
#     @tag("batch")
#     def batch_predict(self):
#         """
#         TODO:
#             1. Luo batch 5-10 yrityksestä
#             2. self.client.post("/batch-predict", json={"companies": batch})
#             3. Tarkista: response.status_code == 200
#         """
#         pass
#
#     # --- Mallin metadata (harvoin) ---
#     @task(1)
#     @tag("info")
#     def model_info(self):
#         """
#         TODO:
#             1. self.client.get("/model/info")
#             2. Tarkista: response.status_code == 200
#         """
#         pass
#
#
# class MarketIntelAdminUser(HttpUser):
#     """Simuloi admin-käyttäjää (harvemmin, raskaampia operaatioita)."""
#
#     wait_time = between(5, 15)
#     weight = 1  # 1/10 käyttäjistä on admin (MarketIntelUser weight=10)
#
#     @task
#     @tag("metrics")
#     def scrape_metrics(self):
#         """
#         TODO: Simuloi Prometheus scrape
#             1. self.client.get("/metrics")
#         """
#         pass


# --- Myös mahdollista tehdä pytest-pohjaisia suorituskykytestejä ---

import pytest
import time


class TestAPIPerformance:
    """Yksinkertaiset suorituskykytestit (ei vaadi Locustia)."""

    @pytest.mark.slow
    def test_predict_latency_under_200ms(self):
        """
        TODO:
            1. Luo TestClient(app)
            2. Mittaa: start = time.perf_counter()
            3. response = client.post("/predict", json={...})
            4. elapsed = time.perf_counter() - start
            5. Assertoi: elapsed < 0.2 (200ms)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    @pytest.mark.slow
    def test_batch_predict_scales_linearly(self):
        """
        TODO:
            1. Mittaa latenssi 1 yritykselle: t1
            2. Mittaa latenssi 10 yritykselle: t10
            3. Assertoi: t10 < t1 * 15 (ei eksponentiaalista kasvua)
               (sallitaan 50% overhead batchille)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    @pytest.mark.slow
    def test_concurrent_requests(self):
        """
        TODO:
            1. Käytä concurrent.futures.ThreadPoolExecutor
            2. Lähetä 20 samanaikaista pyyntöä
            3. Assertoi: kaikki palauttavat 200
            4. Assertoi: keskimääräinen latenssi < 500ms
        """
        raise NotImplementedError("Toteuta tämä testi!")
