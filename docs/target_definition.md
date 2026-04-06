# Target Definition — Market Intelligence Connector V1

> Kanoninen tekninen määrittely. Kaikki muu dokumentaatio (MODEL_CARD.md,
> features.py, model.py, training.py, API response schema) PITÄÄ olla
> yhdenmukainen tämän dokumentin kanssa.

## 1. Target

**`closed_within_24_months`** — binary classification.

| Kenttä | Arvo |
|--------|------|
| Nimi | `closed_within_24_months` |
| Tyyppi | `int`, 0 tai 1 |
| `1` | Yritys muuttuu ei-aktiiviseksi / lopetetuksi / konkurssissa olevaksi 24 kk sisällä snapshot-ajankohdasta |
| `0` | Yritys on edelleen aktiivinen 24 kk kohdalla |
| Prediction horizon | 24 kuukautta |

## 2. Prediction Type

**Supervised binary classification.**

| Malli | Rooli |
|-------|-------|
| **ML-malli** (LogisticRegression → GradientBoosting/XGBoost) | Päämalli |
| **Rule-based `context_score`** | Baseline / fallback / vertailukohta |

API palauttaa molemmat. ML-malli on ensisijainen.

## 3. Label Construction

```
Jokaiselle yritykselle:
  1. Valitse snapshot_date (esim. 2022-01-01)
  2. Hae yrityksen tiedot snapshot_date-hetkellä (point-in-time)
  3. Tarkista status 24 kk myöhemmin (2024-01-01):
     - Jos status = lopetettu / konkurssi / ei-aktiivinen → label = 1
     - Jos status = aktiivinen → label = 0
  4. Yritykset joiden 24 kk ei ole vielä kulunut → poistetaan datasetistä
```

**Tärkeää:**
- Label tulee PRH:n `company_status` -kentästä, mutta VAIN tulevaisuuden
  statuksesta (24 kk snapshot-hetken jälkeen)
- Snapshot-hetken status EI ole feature (ks. kohta 5: kielletyt featuret)
- Dataset vaatii vähintään 24 kk vanhaa dataa

## 4. Input Schema — Sallitut featuret

Kaikki featuret PITÄÄ olla **point-in-time safe**: saatavilla snapshot-hetkellä,
eivät sisällä tietoa target-ikkunan ajalta tai sen jälkeen.

### PRH-featuret (yrityskohtaisia)

| Feature | Lähde | Tyyppi | Esimerkki |
|---------|-------|--------|-----------|
| `company_form` | PRH | str (kategoria) | `"OY"` |
| `registration_date` | PRH | date | `"2005-03-15"` |
| `industry_code` | PRH | str (TOL 2008) | `"62010"` |
| `postcode` | PRH | str | `"00100"` |

### StatFin-featuret (toimiala-/aluetason aggregaatit)

| Feature | Lähde | Tyyppi | Esimerkki |
|---------|-------|--------|-----------|
| `industry_company_count` | StatFin | int | `4523` |
| `industry_avg_turnover` | StatFin | float | `850000.0` |
| `industry_avg_employees` | StatFin | float | `12.5` |
| `industry_birth_rate` | StatFin | float | `0.08` |
| `industry_death_rate` | StatFin | float | `0.05` |
| `region_company_density` | StatFin | float | `325.0` |

### Lasketut featuret (johdetaan inputeista)

| Feature | Laskenta |
|---------|----------|
| `company_age_years` | `snapshot_date - registration_date` |
| `industry_net_growth` | `industry_birth_rate - industry_death_rate` |
| `age_vs_industry_median` | `company_age_years - industry_median_age` |

## 5. Kielletyt featuret (leakage)

| Feature | Syy |
|---------|-----|
| `company_status` (nykyinen tai tuleva) | Sisältää suoraan targetin. Snapshot-hetken status on sallittu VAIN jos se on "aktiivinen" (muut suodatetaan pois datasetistä). |
| `deregistration_date` | Suora leakage: kertoo lopettamispäivän |
| `liquidation_status` | Suora leakage: kertoo selvitystilan |
| Mikä tahansa target-ikkunan aikainen tai jälkeinen tieto | Featuret saavat sisältää VAIN snapshot-hetken tietoa |

## 6. Output Schema (API Response)

```json
{
    "business_id": "1234567-8",
    "ml_score": 0.27,
    "baseline_context_score": 0.41,
    "risk_band": "medium",
    "top_factors": [
        "company_age_years",
        "industry_death_rate",
        "region_company_density"
    ],
    "model_version": "v1",
    "baseline_version": "v1"
}
```

| Kenttä | Kuvaus |
|--------|--------|
| `ml_score` | P(closed_within_24_months), ML-mallin tuottama todennäköisyys (0–1) |
| `baseline_context_score` | Rule-based context score (0–1), vertailukohta |
| `risk_band` | Johdettu `ml_score`:sta: low (<0.3), medium (0.3–0.6), high (>0.6) |
| `top_factors` | Tärkeimmät featuret (feature importance / SHAP) |
| `model_version` | ML-mallin versio |
| `baseline_version` | Baseline-säännöstön versio |

## 7. Evaluation Metrics

Koska luokkajakauma on todennäköisesti vino (enemmistö yrityksistä ei lopeta),
metriikat valitaan sen mukaan:

| Metriikka | Ensisijainen? | Miksi |
|-----------|---------------|-------|
| **PR-AUC** | Kyllä | Paras vinoutuneelle datalle |
| **ROC-AUC** | Kyllä | Yleinen vertailumetriikka |
| **Precision @ threshold** | Kyllä | Paljonko vääriä hälytyksiä? |
| **Recall @ threshold** | Kyllä | Paljonko jää huomaamatta? |
| **Calibration** | Kyllä | Onko P(closed) oikeasti todennäköisyys? |
| Accuracy | Ei | Harhaanjohtava vinoutuneella datalla |
| F1 | Toissijainen | Hyödyllinen threshold-valinnassa |

### Baseline-vertailu

| Vertailu | Kuvaus |
|----------|--------|
| ML-malli vs DummyClassifier | Onko malli parempi kuin arvaus? |
| ML-malli vs LogisticRegression | Onko monimutkainen malli tarpeellinen? |
| ML-malli vs rule-based context_score | Voittaako ML heuristiikan? |

## 8. Model Selection (V1)

| Vaihe | Malli | Tarkoitus |
|-------|-------|-----------|
| Baseline 1 | DummyClassifier (stratified) | Absoluuttinen pohja |
| Baseline 2 | LogisticRegression | Yksinkertainen supervised baseline |
| Baseline 3 | Rule-based context_score | Heuristinen vertailukohta |
| Päämalli | GradientBoosting / XGBoost / LightGBM | Paras suorituskyky |

## 9. Synthetic Data Policy

```
SÄÄNTÖ: Production training, evaluation, and serving must use real data only.
        Synthetic data is allowed only for:
        - Development and local testing
        - Pipeline smoke tests and CI
        - Load testing and performance benchmarks
        - Fallback-demo when APIs are unavailable

Synthetic data MUST be clearly tagged:
        - data source column: "synthetic" vs "prh" vs "statfin"
        - MLflow tag: synthetic_data=true/false
        - API response: data_source field

LABELIT:
        - Synteettiselle datalle SAA generoida labeleita testaukseen
        - Synteettisillä labeleilla koulutettu malli EI saa mennä tuotantoon
        - Evaluointiraporteissa synteettinen data merkitään selvästi
```

## 10. Data Sources

| Lähde | API | Käyttö | Status |
|-------|-----|--------|--------|
| PRH YTJ API | `avoindata.prh.fi/opendata-ytj-api/v3` | Yrityksen perustiedot + status (label-lähde) | V1 |
| StatFin PxWeb API | `pxdata.stat.fi/PxWeb/api/v1/fi/StatFin` | Toimiala- ja aluetilastot | V1 |
| PRH tilinpäätösdata | `avoindata.prh.fi` (digitaalinen tilinpäätös) | Yrityskohtainen talousdata | V2 (tutkittava) |

## 11. Version History

| Versio | Päivä | Muutos |
|--------|-------|--------|
| 1.0 | 2025-XX-XX | Scoring/ranking target (context_score) |
| 2.0 | 2025-XX-XX | Supervised binary classification (closed_within_24_months) |

## 12. Hyväksyntä

- [x] Target lukittu: `closed_within_24_months`
- [x] Prediction type: supervised binary classification
- [x] Baseline määritelty: rule-based context_score
- [ ] Label construction implementoitu (labeling.py)
- [ ] Input schema vahvistettu API-dokumentaatiosta
- [ ] Output schema implementoitu API:ssa
- [ ] Leakage-featuret estetty features.py:ssä
- [ ] Evaluation metrics implementoitu evaluation.py:ssä
- [ ] Synthetic data policy implementoitu synthetic_data.py:ssä
- [ ] Model selection pipeline implementoitu training.py:ssä
