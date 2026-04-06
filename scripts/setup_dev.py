"""
PARANNUS: Kehitysympäristön pystytys
======================================

Aja tämä skripti kerran projektin alussa:
    python scripts/setup_dev.py

Skripti tekee:
1. Luo virtuaaliympäristön
2. Asentaa riippuvuudet
3. Luo .env-tiedoston oletusarvoilla
4. Alustaa Gitin
5. Alustaa DVC:n
6. Luo tarvittavat kansiot
7. Tarkistaa Python-version

OPPIMISAIHEET:
--------------
- Kehitysympäristön automatisointi
- subprocess-moduuli: ulkoisten komentojen ajaminen Pythonista
- Path-operaatiot: kansioiden luonti, tiedostojen tarkistus
- Idempotenttisuus: skriptin voi ajaa uudelleen turvallisesti
"""

import sys
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent

REQUIRED_PYTHON_VERSION = (3, 10)

REQUIRED_DIRS = [
    "data/raw",
    "data/processed",
    "models",
    "reports",
    "reports/lineage",
]

DEFAULT_ENV_CONTENT = """\
# Market Intelligence Connector - Ympäristöasetukset
# Kopioi tämä .env.example -> .env ja muokkaa tarvittaessa

ENVIRONMENT=development
LOG_LEVEL=DEBUG
LOG_FORMAT=console

# MLflow
MLFLOW_TRACKING_URI=mlruns

# API asetukset
API_TIMEOUT_SECONDS=10
API_MAX_RETRIES=3

# Synteettinen data (true = käytä synteettistä, false = käytä oikeaa API:a)
USE_SYNTHETIC_DATA=true

# Alerting (valinnainen)
ALERT_ENABLED=false
# SLACK_WEBHOOK_URL=https://hooks.slack.com/services/xxx/yyy/zzz
"""


def check_python_version():
    """
    Tarkistaa Python-version.

    TODO:
        1. Hae nykyinen Python-versio: sys.version_info
        2. Vertaa REQUIRED_PYTHON_VERSION:iin
        3. Jos liian vanha -> tulosta varoitus ja keskeytä
        4. Tulosta: f"Python {sys.version_info.major}.{sys.version_info.minor} ✓"
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_directories():
    """
    Luo tarvittavat kansiot.

    TODO:
        1. Iteroi REQUIRED_DIRS
        2. Luo kansiot: (PROJECT_ROOT / d).mkdir(parents=True, exist_ok=True)
        3. Tulosta luodut kansiot
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_env_file():
    """
    Luo .env-tiedosto oletusarvoilla (jos ei jo olemassa).

    TODO:
        1. Tarkista onko .env jo olemassa
        2. Jos ei: kirjoita DEFAULT_ENV_CONTENT
        3. Jos on: tulosta "  .env already exists, skipping"
        4. Luo myös .env.example (tämä commitataan Gitiin, .env ei)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def init_git():
    """
    Alustaa Git-repositoryn.

    TODO:
        1. Tarkista onko .git/ jo olemassa
        2. Jos ei: subprocess.run(["git", "init"], cwd=PROJECT_ROOT)
        3. Tee ensimmäinen commit:
           - subprocess.run(["git", "add", "."])
           - subprocess.run(["git", "commit", "-m", "Initial project structure"])
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def init_dvc():
    """
    Alustaa DVC:n (Data Version Control).

    TODO:
        1. Tarkista onko .dvc/ jo olemassa
        2. Jos ei: subprocess.run(["dvc", "init"], cwd=PROJECT_ROOT)
        3. Käsittele tilanne jossa DVC ei ole asennettu (FileNotFoundError)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def install_dependencies():
    """
    Asentaa Python-riippuvuudet.

    TODO:
        1. subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        2. Tarkista onnistuiko (return code)
        3. Tulosta asennuksen tulos
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def run_smoke_test():
    """
    Ajaa pikatestin että kaikki importit toimivat.

    TODO:
        1. Yritä importata jokainen tärkeä kirjasto:
           import pandas, numpy, sklearn, mlflow, fastapi, ...
        2. Tulosta onnistuneet ja epäonnistuneet importit
        3. Tämä auttaa löytämään asennusongelmat heti
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def main():
    """
    TODO:
        1. Tulosta "Setting up Market Intelligence Connector..."
        2. Kutsu jokainen setup-funktio järjestyksessä:
           - check_python_version()
           - create_directories()
           - create_env_file()
           - install_dependencies()
           - init_git()
           - init_dvc()
           - run_smoke_test()
        3. Tulosta "Setup complete! Start with: python -m src.data_ingestion"
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
