# Model Card: Market Intelligence Connector

## Mallin yleiskuvaus

| Kenttä | Arvo |
|--------|------|
| **Nimi** | market-intel-closure-risk |
| **Versio** | TODO: täydennä koulutuksen jälkeen |
| **Tyyppi** | Supervised binary classification |
| **Target** | `closed_within_24_months` |
| **Algoritmi** | GradientBoosting / XGBoost (+ LogisticRegression baseline) |
| **Koulutuspäivä** | TODO: täydennä |
| **Tekijä** | TODO: sinun nimesi |
| **Kanoninen määrittely** | [docs/target_definition.md](docs/target_definition.md) |

## Mitä malli tekee

Malli ennustaa **todennäköisyyden, että suomalainen yritys lopettaa
toimintansa 24 kuukauden sisällä** (`P(closed_within_24_months)`).

- **`ml_score`**: ML-mallin tuottama todennäköisyys (0–1)
- **`baseline_context_score`**: Rule-based heuristinen score (0–1), vertailukohta
- **`risk_band`**: Johdettu ml_score:sta — low (<0.3), medium (0.3–0.6), high (>0.6)
- **`top_factors`**: Tärkeimmät featuret jotka vaikuttivat ennusteeseen (SHAP / feature importance)

### Label

`1` = yritys muuttuu ei-aktiiviseksi / lopetetuksi / konkurssissa olevaksi 24 kk sisällä snapshot-ajankohdasta.
`0` = yritys on edelleen aktiivinen 24 kk kohdalla.

Label tulee PRH:n `company_status` -kentästä (historiallinen, point-in-time).

## Mitä malli EI tee

Malli **ei ole eikä väitä olevansa**:

- **Luottoluokitus** — vaatisi maksuhäiriö- ja luottotietoja
- **Vakavaraisuusennuste** — vaatisi tilinpäätösdataa (tase, tulos, kassavirta)
- **Kasvuennuste** — eri target, eri data
- **Absoluuttinen totuus** — malli arvioi riskin, ei päätä yrityksen kohtaloa

## Intended Use

- **Tarkoitettu**: Suomalaisten yritysten sulkeutumisriskin arviointi
  toimiala- ja aluekontekstin perusteella. Priorisointi, analyysi, screening.
- **Käyttäjät**: Analyytikot, tutkijat, business intelligence -tiimit
- **Ympäristö**: REST API (FastAPI), batch-analyysi
- **Päätöksenteko**: Malli tukee ihmisen päätöksentekoa, ei korvaa sitä

## Out of Scope

- Yksittäisen yrityksen rahoitus- tai investointipäätökset
- Luotonanto tai vakuutushinnoittelu
- Julkishallinnon päätöksenteko ilman ihmisen arviointia
- Henkilöihin kohdistuvat päätökset (rekrytointi, palvelut)

## Datalähteet

| Lähde | API | Sisältö | Status |
|-------|-----|---------|--------|
| PRH YTJ API | `avoindata.prh.fi/opendata-ytj-api/v3` | Perustiedot + status (label-lähde) | V1 |
| StatFin PxWeb API | `pxdata.stat.fi/PxWeb/api/v1/fi/StatFin` | Toimiala- ja aluetilastot | V1 |
| PRH tilinpäätösdata | `avoindata.prh.fi` (digitaalinen tilinpäätös) | Yrityskohtainen talousdata | V2 (tutkittava) |

## Featuret

### Käytetyt (point-in-time safe)

| Feature | Lähde | Tyyppi | Kuvaus |
|---------|-------|--------|--------|
| `company_form` | PRH | str | Yritysmuoto (OY, OYJ, KY, AY, TMI) |
| `registration_date` | PRH | date | Perustamispäivä |
| `company_age_years` | Laskettu | float | snapshot_date - registration_date |
| `industry_code` | PRH | str | TOL 2008 -toimialakoodi |
| `postcode` | PRH | str | Yrityksen postinumero |
| `industry_company_count` | StatFin | int | Toimialan yritysmäärä |
| `industry_avg_turnover` | StatFin | float | Toimialan keskim. liikevaihto |
| `industry_avg_employees` | StatFin | float | Toimialan keskim. henkilöstö |
| `industry_birth_rate` | StatFin | float | Uusien yritysten syntyvyys |
| `industry_death_rate` | StatFin | float | Lopettaneiden yritysten osuus |
| `region_company_density` | StatFin | float | Alueen yrityskeskittymä |
| `industry_net_growth` | Laskettu | float | birth_rate - death_rate |
| `age_vs_industry_median` | Laskettu | float | company_age - industry_median |

### Kielletyt (leakage-riski)

| Feature | Syy |
|---------|-----|
| `company_status` (nykyinen/tuleva) | Sisältää suoraan targetin |
| `deregistration_date` | Suora leakage |
| `liquidation_status` | Suora leakage |
| Mikä tahansa target-ikkunan aikainen tieto | Point-in-time rikkomus |

## Suorituskyky

### Päämetriikat

| Metriikka | Train | Test | CV |
|-----------|-------|------|----|
| PR-AUC | TODO | TODO | TODO |
| ROC-AUC | TODO | TODO | TODO |
| Precision @ threshold | TODO | TODO | TODO |
| Recall @ threshold | TODO | TODO | TODO |
| Calibration (Brier) | TODO | TODO | TODO |

### Mallien vertailu

| Malli | PR-AUC | ROC-AUC | Rooli |
|-------|--------|---------|-------|
| DummyClassifier (stratified) | TODO | TODO | Absoluuttinen pohja |
| LogisticRegression | TODO | TODO | Yksinkertainen supervised baseline |
| Rule-based context_score | TODO | TODO | Heuristinen baseline |
| **GradientBoosting / XGBoost** | TODO | TODO | **Päämalli** |

### Threshold-valinta

| Threshold | Precision | Recall | F1 | Käyttötapaus |
|-----------|-----------|--------|----|--------------|
| 0.3 | TODO | TODO | TODO | Korkea recall (harvempi jää huomaamatta) |
| 0.5 | TODO | TODO | TODO | Tasapainoinen |
| 0.7 | TODO | TODO | TODO | Korkea precision (vähemmän vääriä hälytyksiä) |

## Rajoitukset

- Malli kattaa vain Suomessa rekisteröidyt yritykset
- Ei yrityskohtaista taloudellista dataa V1:ssä — featuret perustuvat
  yritysprofiiliin ja toimiala-/aluekontekstiin
- StatFin-aggregaatit päivittyvät harvoin — voi olla vanhentuneita
  nopeasti muuttuvilla toimialoilla
- Pienet ja harvinaiset toimialat ovat aliedustettuja
- Luokkajakauma on todennäköisesti vino (enemmistö ei lopeta)
- 24 kk prediction horizon voi olla liian pitkä joillain toimialoilla

## Bias-analyysi

TODO: Analysoi koulutuksen jälkeen:
- Onko malli tasapuolinen eri yritysmuotojen välillä (OY vs TMI)?
- Onko alueellista biasta (Helsinki/pääkaupunkiseutu vs muu Suomi)?
- Ovatko pienet toimialat systemaattisesti ali-/yliarvioituja?
- Onko yrityksen iällä liian suuri/pieni vaikutus?
- Onko false positive rate tasainen eri segmenteissä?

## Eettinen arviointi

- **Väärän ennusteen haitta**: Yritys voidaan virheellisesti merkitä
  korkeariskiseksi → voi vaikuttaa yrityksen maineeseen tai
  analyytikoiden päätöksiin. Ei kuitenkaan automaattisia seurauksia.
- **Ei käytetä**: Luotonantoon, rekrytointiin, vakuutuksiin tai
  julkisiin päätöksiin ilman ihmisen arviointia.
- **Läpinäkyvyys**: `top_factors` kertoo käyttäjälle miksi ennuste
  on mitä se on. SHAP-arvot mahdollistavat yrityskohtaisen selityksen.

## Synteettisen datan politiikka

```
Production training, evaluation, and serving: ONLY real data.
Synthetic data allowed for: development, testing, CI, load simulation, fallback-demo.
Synthetic data MUST be tagged: data_source="synthetic" vs "prh"/"statfin".
Synthetic labels: allowed for testing, NOT for production model training.
```

## API Response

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
| `ml_score` | P(closed_within_24_months), 0–1 |
| `baseline_context_score` | Rule-based context score, 0–1 |
| `risk_band` | low / medium / high (johdettu ml_score:sta) |
| `top_factors` | Feature importance / SHAP top contributors |
| `model_version` | ML-mallin versio |
| `baseline_version` | Baseline-säännöstön versio |

## Versiohistoria

| Versio | Päivämäärä | Muutokset |
|--------|------------|-----------|
| v1.0 | TODO | Supervised binary classification, PRH + StatFin data |

## MLflow-viittaus

- **Experiment**: market-intel-closure-risk
- **Run ID**: TODO
- **Model Registry**: models:/market-intel-closure-risk/Production
