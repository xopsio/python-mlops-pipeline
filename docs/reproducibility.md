# ML Reproducibility Checklist

## OPPIMISAIHEET
- ML-kokeen toistettavuus on tieteellisen menetelmän perusvaatimus
- "Toimii minun koneellani" ei riitä — kokeen pitää olla toistettavissa
- Toistettavuus on myös liiketoimintakriittistä: auditointivaatimukset

## Tarkistuslista

### 1. Koodi
- [ ] Kaikki koodi versionhallinnassa (Git)
- [ ] Ei kovakoodattuja polkuja tai arvoja (käytä `config.py`)
- [ ] Kaikki riippuvuudet `requirements.txt`:ssä versioilla
- [ ] `pyproject.toml` määrittelee Python-version

### 2. Data
- [ ] Raakadata versioitu DVC:llä (`dvc add data/raw/`)
- [ ] Data contracts määrittelevät skeeman (`src/contracts.py`)
- [ ] Prosessointi on deterministinen (ei satunnaista käyttäytymistä ilman seediä)
- [ ] Datan lähde dokumentoitu (API URL, päivämäärä, parametrit)

### 3. Random seeds
- [ ] `random.seed(42)` kaikissa satunnaisfunktioissa
- [ ] `np.random.seed(42)` NumPy-operaatioissa
- [ ] `train_test_split(..., random_state=42)`
- [ ] Mallin `random_state=42` (RandomForest, XGBoost)
- [ ] Konfiguroitava: `config.py` → `random_seed` -asetus

### 4. Ympäristö
- [ ] Python-versio lukittu (`pyproject.toml`, Dockerfile)
- [ ] Riippuvuuksien versiot lukittu (`pip freeze > requirements-lock.txt`)
- [ ] Docker-image tagit kiinnitetty (ei `latest`)
- [ ] OS-tason riippuvuudet dokumentoitu

### 5. Experiment tracking
- [ ] Jokainen run tallennettu MLflowiin
- [ ] Parametrit logattu: `mlflow.log_param()`
- [ ] Metriikat logattu: `mlflow.log_metric()`
- [ ] Malli tallennettu: `mlflow.sklearn.log_model()`
- [ ] Data hash logattu: `mlflow.log_param("data_hash", hash(df))`
- [ ] Git commit hash logattu: `mlflow.set_tag("git_commit", commit_sha)`

### 6. Pipeline
- [ ] DVC pipeline (`dvc.yaml`) määrittelee kaikki vaiheet
- [ ] `dvc repro` tuottaa saman tuloksen
- [ ] `dvc metrics diff` näyttää metriikamuutokset

### 7. Validointi
Kokeen toistettavuuden testaus:

```bash
# 1. Kloonaa repo puhtaaseen kansioon
git clone <repo> /tmp/repro-test
cd /tmp/repro-test

# 2. Asenna riippuvuudet
python -m venv .venv && .venv/bin/activate
pip install -r requirements.txt

# 3. Aja pipeline
USE_SYNTHETIC_DATA=true dvc repro

# 4. Vertaa metriikoita alkuperäiseen
dvc metrics diff  # Pitäisi olla identtinen!
```

## Anti-patterns (vältä näitä)

| Anti-pattern | Miksi huono | Korjaus |
|-------------|------------|---------|
| `pip install pandas` (ilman versiota) | Eri versio voi rikkoa koodin | `pandas>=2.0.0,<3.0.0` |
| `df.sample(frac=0.8)` (ilman seediä) | Eri tulos joka ajolla | `df.sample(frac=0.8, random_state=42)` |
| Kovakoodattu polku `/Users/minä/data` | Ei toimi muilla | `config.py` tai `Path(__file__).parent` |
| `from latest` Dockerissa | Image muuttuu ilman varoitusta | `FROM python:3.11.7-slim` |
| "Kopioin datan Slackista" | Data katoaa | `dvc add data/raw/` |
| Notebook-solujen ajojärjestys | Tulos riippuu ajojärjestyksestä | Restart & Run All |

## Kokeiletehtävä

TODO: Testaa oman projektisi toistettavuus:
1. Tee muutos malliin (vaihda hyperparametria)
2. Aja `dvc repro`
3. Tarkista `dvc metrics diff` — onko muutos odotettu?
4. Palauta alkuperäinen: `git checkout .` + `dvc checkout`
5. Aja `dvc repro` uudelleen — saatko saman tuloksen kuin alussa?
