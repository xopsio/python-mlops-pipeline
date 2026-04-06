# Market Intelligence Connector — ML Engineering / Production ML

End-to-end ML-järjestelmä suomalaisten yritysten sulkeutumisriskin ennustamiseen. Supervised binary classification -malli ennustaa todennäköisyyden, että yritys lopettaa toimintansa 24 kuukauden sisällä (`closed_within_24_months`). Yhdistää PRH:n yritystiedot ja StatFin-aggregaatit. Rule-based context score toimii baselinena.

> **Target-määrittely:** [docs/target_definition.md](docs/target_definition.md)
> **Model Card:** [MODEL_CARD.md](MODEL_CARD.md)

## Arkkitehtuuri

```
┌─────────────┐     ┌──────────────┐     ┌───────────────┐     ┌─────────────┐
│  Data       │────▶│  Feature     │────▶│  Model        │────▶│  FastAPI     │
│  Ingestion  │     │  Engineering │     │  Training     │     │  Serving     │
│  (PRH/      │     │  (Pandas,    │     │  (sklearn,    │     │  (REST API)  │
│   StatFin)  │     │   sklearn)   │     │   MLflow)     │     │             │
└─────────────┘     └──────────────┘     └───────────────┘     └─────────────┘
       │                    │                    │                     │
       ▼                    ▼                    ▼                     ▼
┌─────────────┐     ┌──────────────┐     ┌───────────────┐     ┌─────────────┐
│  Data       │     │  Data        │     │  Experiment   │     │  Monitoring  │
│  Validation │     │  Versioning  │     │  Tracking     │     │  (Drift,     │
│  (Pandera)  │     │  (DVC)       │     │  (MLflow)     │     │   Prometheus)│
└─────────────┘     └──────────────┘     └───────────────┘     └─────────────┘
```

## Projektin rakenne

```
market-intel-ml/
├── data/
│   ├── raw/                    # Raakadata (API-vastaukset)
│   └── processed/              # Prosessoitu data (Parquet)
├── models/                     # Tallennetut mallit
├── docs/
│   ├── adr/                        # Architecture Decision Records
│   │   ├── 001-python-ml-stack.md  # Teknologiavalinnat ja perustelut
│   │   └── 002-data-storage-format.md # Datan tallennusmuodon valinta
│   ├── target_definition.md        # Kanoninen target-määrittely (LUKI ENSIN)
│   ├── runbook.md                  # Incident response playbook
│   ├── reproducibility.md          # ML-toistettavuuden tarkistuslista
│   └── deployment_strategies.md    # A/B, canary, shadow mode
├── grafana/
│   └── dashboards/
│       └── market-intel.json       # Grafana dashboard provisioning
├── notebooks/
│   ├── 01_eda.ipynb                # Exploratory Data Analysis
│   ├── 02_model_analysis.ipynb     # Syvempi mallianalyysi + refaktorointiharjoitus
│   ├── 03_debugging_challenges.ipynb # Debugging-harjoitukset (buginen koodi)
│   └── 04_experiment_comparison.ipynb # MLflow-runien vertailu ja visualisointi
├── reports/
│   └── lineage/                    # Model lineage -tietueet
├── scripts/
│   └── setup_dev.py                # Kehitysympäristön automaattinen pystytys
├── src/
│   ├── __init__.py
│   ├── config.py               # Keskitetty konfiguraatio (pydantic-settings)
│   ├── contracts.py            # Data contracts (pipeline-vaiheiden sopimukset)
│   ├── exceptions.py           # Custom exception -hierarkia
│   ├── feature_store.py        # Yksinkertainen lokaali feature store
│   ├── synthetic_data.py       # Synteettinen data (API fallback + testaus)
│   ├── data_ingestion.py       # Vaihe 1: Datan keräys (PRH + StatFin)
│   ├── features.py             # Vaihe 2: Feature engineering
│   ├── model.py                # Vaihe 2: Mallikehitys ja evaluointi
│   ├── training.py             # Vaihe 3: MLflow-integraatio
│   ├── tuning.py               # Vaihe 3: Optuna hyperparameter tuning
│   ├── pipeline.py             # Vaihe 4: Prefect-pipeline
│   ├── validation.py           # Vaihe 4: Data validation (Pandera)
│   ├── model_validation.py     # Vaihe 4: Model validation gate
│   ├── api/
│   │   ├── __init__.py
│   │   └── app.py              # Vaihe 5: FastAPI-palvelu
│   └── monitoring/
│       ├── __init__.py
│       ├── drift.py            # Vaihe 6: Evidently AI drift-monitorointi
│       ├── logging_config.py   # Vaihe 6: Structured logging (structlog)
│       ├── metrics.py          # Vaihe 6: Prometheus-metriikat
│       └── retraining.py       # Vaihe 6: Automaattinen uudelleenkoulutus
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Jaetut pytest-fixturet
│   ├── test_checkpoints.py     # UUSI: Vaiheiden tarkistuspisteet
│   ├── test_integration.py     # UUSI: End-to-end integraatiotestit
│   ├── test_data_validation.py # Data-testit
│   ├── test_features.py        # Feature-testit
│   ├── test_model.py           # Malli-testit
│   ├── test_api.py             # API-testit
│   ├── test_load.py            # Load testing (Locust + pytest perf)
│   └── test_monitoring.py      # Monitoring-testit
├── .github/
│   └── workflows/
│       └── ml-pipeline.yml     # CI/CD GitHub Actions
├── .gitignore
├── .dockerignore
├── .dvcignore
├── .env.example                # Ympäristömuuttujien template
├── .pre-commit-config.yaml     # Git hooks (automaattinen laatutarkistus)
├── dvc.yaml                    # DVC pipeline (toistettava data pipeline)
├── prometheus/
│   └── prometheus.yml          # Prometheus scrape -konfiguraatio
├── Dockerfile                  # API: multi-stage build + health check
├── docker-compose.yml          # API + MLflow + Prometheus + Grafana
├── Makefile                    # Komentosarjat
├── pyproject.toml              # Projektin metadata + tool config
├── requirements.txt            # Python-riippuvuudet
├── MODEL_CARD.md               # Mallin dokumentaatio
└── README.md                   # Tämä tiedosto
```

## Vaiheet ja tarkistuspisteet

Opiskele omaan tahtiisi. Jokaisen vaiheen lopussa aja tarkistuspiste:

```bash
pytest tests/test_checkpoints.py -k "phase1" -v   # Vaihe 1 valmis?
pytest tests/test_checkpoints.py -k "phase2" -v   # Vaihe 2 valmis?
# jne.
```

### Vaihe 1: Data Engineering
| Oppimisaiheet | Tiedostot |
|---------------|-----------|
| NumPy, Pandas, EDA, requests, Parquet | `data_ingestion.py`, `synthetic_data.py`, `config.py`, `exceptions.py`, `notebooks/01_eda.ipynb` |

### Vaihe 2: Feature Engineering + Mallit
| Oppimisaiheet | Tiedostot |
|---------------|-----------|
| Feature engineering, scikit-learn Pipeline, ColumnTransformer, evaluointi | `features.py`, `model.py` |

### Vaihe 3: Experiment Tracking
| Oppimisaiheet | Tiedostot |
|---------------|-----------|
| MLflow, Optuna, model registry, refaktorointi (model.py → training.py) | `training.py`, `tuning.py` |

### Vaihe 4: Pipeline + Validation
| Oppimisaiheet | Tiedostot |
|---------------|-----------|
| Prefect, Pandera, model validation gate, quality thresholds | `pipeline.py`, `validation.py`, `model_validation.py` |

### Vaihe 5: API + Deployment
| Oppimisaiheet | Tiedostot |
|---------------|-----------|
| **Toteuta ensin:** `logging_config.py`, `metrics.py` (Vaihe 6) |
| FastAPI, Pydantic, Docker, CI/CD, security | `api/app.py`, `Dockerfile`, `docker-compose.yml`, CI/CD |

### Vaihe 6: Monitoring + Production
| Oppimisaiheet | Tiedostot |
|---------------|-----------|
| Evidently AI, structlog, Prometheus, Grafana, retraining | `monitoring/drift.py`, `logging_config.py`, `metrics.py`, `retraining.py` |

### Integraatiovaihe (Vaiheiden 4–5 välissä tai lopussa)
| Oppimisaiheet | Tiedostot |
|---------------|-----------|
| End-to-end testaus, koko pipelinen yhdistäminen, profiling | `tests/test_integration.py`, `notebooks/02_model_analysis.ipynb` |

## Asennus

TODO: Täydennä kun olet toteuttanut projektin:

```bash
# Kloonaa repo
git clone <repo-url>
cd market-intel-ml

# Luo virtuaaliympäristö
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Asenna riippuvuudet
pip install -r requirements.txt
```

## Käyttö

TODO: Täydennä kun endpointit on toteutettu:

```bash
# Aja data pipeline
make ingest

# Rakenna featuret
make features

# Kouluta malli
make train

# Käynnistä API
make run-api

# Käynnistä MLflow UI
make run-mlflow

# Aja testit
make test

# Docker
make docker-up
```

## API-dokumentaatio

TODO: Täydennä kun API on toteutettu:

| Endpoint | Metodi | Kuvaus |
|----------|--------|--------|
| `/predict` | POST | Ennusta yrityksen tiedoilla |
| `/batch-predict` | POST | Massaennustus |
| `/model/info` | GET | Nykyisen mallin metadata |
| `/health` | GET | Terveystarkistus |
| `/metrics` | GET | Prometheus-metriikat |

## Datalähteet

- **PRH Avoin Data (YTJ)**: https://avoindata.prh.fi/ytj.html
- **StatFin (Tilastokeskus)**: https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin/

## Teknologiat

- **Data**: Pandas, NumPy, Parquet, DVC
- **ML**: scikit-learn, XGBoost, Optuna
- **Tracking**: MLflow
- **Validation**: Pandera / Great Expectations
- **Pipeline**: Prefect
- **Serving**: FastAPI, Uvicorn
- **Monitoring**: Evidently AI, Prometheus, structlog
- **Infra**: Docker, GitHub Actions

## Tärkeät muistutukset

1. **Kirjoita koodi itse** — Virheistä oppii eniten
2. **Tee pieniä committeja** — `git commit -m "Tehty X"` jokaisen tehtävän jälkeen
3. **Testaa jatkuvasti** — TDD: kirjoita testi ensin, sitten koodi
4. **Lue virheilmoitukset** — Traceback kertoo tarkalleen missä virhe on
5. **Ajattele tuotantoa alusta asti** — Koodi päätyy Dockeriin ja CI/CD-putkeen
6. **Dokumentoi päätökset** — Miksi valitsit tietyn mallin? Kirjaa experiment logiin.
7. **Käytä konfiguraatiota** — Älä kovakoodaa URL:ja, polkuja tai kynnysarvoja (käytä `config.py`)
8. **Käsittele virheet** — Käytä custom exceptioita, älä yleistä `except Exception`
9. **Profiloi** — Mittaa suorituskykyä: `%timeit`, `memory_profiler`, `line_profiler`
10. **Refaktoroi** — Notebook → moduuli, DRY-periaate, peer review itsellesi

## Aloitus

```bash
python scripts/setup_dev.py   # Pystyttää koko kehitysympäristön
```

Tai manuaalisesti:
```bash
python -m venv .venv
.venv\Scripts\activate         # Windows
pip install -r requirements.txt
```

## Debugging-harjoitukset

Avaa `notebooks/03_debugging_challenges.ipynb` kun haluat harjoitella
bugien löytämistä ja korjaamista. Sisältää 7 haastetta helposta vaikeaan.
