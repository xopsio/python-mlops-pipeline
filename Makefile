.PHONY: install test lint format run-api run-pipeline run-mlflow docker-up docker-down clean setup help

# === Help ===
help:  ## Näytä kaikki komennot
	@echo.
	@echo  Market Intelligence Connector - Komennot
	@echo  =========================================
	@echo.
	@echo  Setup:
	@echo    make setup           Pystytä kehitysympäristö
	@echo    make install          Asenna riippuvuudet
	@echo    make pre-commit       Asenna pre-commit hookit
	@echo.
	@echo  Code Quality:
	@echo    make lint             Ruff + mypy tarkistukset
	@echo    make format           Ruff formatointi
	@echo    make security         Riippuvuuksien tietoturva
	@echo.
	@echo  Testing:
	@echo    make test             Kaikki testit + coverage
	@echo    make test-data        Data validation testit
	@echo    make test-model       Malli-testit
	@echo    make test-api         API-testit
	@echo    make test-integration End-to-end testit
	@echo    make test-load        Suorituskykytestit (Locust)
	@echo    make checkpoint-N     Vaiheen N tarkistuspiste (1-6)
	@echo.
	@echo  Pipeline:
	@echo    make ingest           Hae data API:sta
	@echo    make synthetic-data   Generoi synteettinen data
	@echo    make features         Rakenna feature-matriisi
	@echo    make train            Kouluta malli (MLflow)
	@echo    make tune             Hyperparameter tuning (Optuna)
	@echo    make dvc-repro        Aja koko DVC pipeline
	@echo    make contracts        Validoi data contractit
	@echo.
	@echo  Services:
	@echo    make run-api          Käynnistä FastAPI (port 8000)
	@echo    make run-mlflow       Käynnistä MLflow UI (port 5000)
	@echo    make docker-up        Docker Compose up
	@echo    make docker-down      Docker Compose down
	@echo.
	@echo  Monitoring:
	@echo    make drift-report     Evidently drift-raportti
	@echo    make retrain          Automaattinen uudelleenkoulutus
	@echo.
	@echo  Profiling:
	@echo    make profile-memory   Muistinkäyttö (memory_profiler)
	@echo    make profile-line     Rivikohtainen suorituskyky
	@echo.

# === Setup ===
setup:
	python scripts/setup_dev.py

pre-commit:
	pre-commit install
	pre-commit run --all-files

install:
	python -m pip install -r requirements.txt

venv:
	python -m venv .venv
	.venv\Scripts\activate && pip install -r requirements.txt

# === Code Quality ===
lint:
	ruff check src/ tests/
	mypy src/

format:
	ruff format src/ tests/

# === Testing ===
test:
	pytest tests/ -v --cov=src --cov-report=term-missing

test-data:
	pytest tests/test_data_validation.py -v

test-model:
	pytest tests/test_model.py -v

test-api:
	pytest tests/test_api.py -v

test-monitoring:
	pytest tests/test_monitoring.py -v

# === Checkpoint Tests (aja vaiheen lopussa) ===
checkpoint-1:
	pytest tests/test_checkpoints.py -k "phase1" -v

checkpoint-2:
	pytest tests/test_checkpoints.py -k "phase2" -v

checkpoint-3:
	pytest tests/test_checkpoints.py -k "phase3" -v

checkpoint-4:
	pytest tests/test_checkpoints.py -k "phase4" -v

checkpoint-5:
	pytest tests/test_checkpoints.py -k "phase5" -v

checkpoint-6:
	pytest tests/test_checkpoints.py -k "phase6" -v

# === Integration Tests ===
test-integration:
	pytest tests/test_integration.py -v -m integration

# === Run Services ===
run-api:
	uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000

run-mlflow:
	mlflow ui --host 0.0.0.0 --port 5000

run-pipeline:
	python -m src.pipeline

# === Docker ===
docker-up:
	docker compose up --build -d

docker-down:
	docker compose down

# === Data Pipeline ===
ingest:
	python -m src.data_ingestion

features:
	python -m src.features

train:
	python -m src.training

tune:
	python -m src.tuning

# === Synthetic Data ===
synthetic-data:
	python -m src.synthetic_data

# === Monitoring ===
drift-report:
	python -m src.monitoring.drift

retrain:
	python -m src.monitoring.retraining

# === DVC Pipeline ===
dvc-repro:
	dvc repro

dvc-dag:
	dvc dag

dvc-metrics:
	dvc metrics show

# === Data Contracts ===
contracts:
	python -m src.contracts

# === Security ===
security:
	pip-audit

# === Load Testing ===
test-load:
	locust -f tests/test_load.py --host http://localhost:8000

test-perf:
	pytest tests/test_load.py -v -m slow

# === Profiling ===
profile-memory:
	python -m memory_profiler src/features.py

profile-line:
	kernprof -l -v src/features.py

# === Cleanup ===
clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .mypy_cache .ruff_cache
