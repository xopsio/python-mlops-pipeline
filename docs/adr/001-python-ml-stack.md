# ADR-001: Python ML Stack -valinnat

## Status
Proposed

## Context
Projekti tarvitsee teknologiavalinnat ML-pipelinelle. Valintakriteerit:
- Oppimisarvo (laajasti käytetty teollisuudessa)
- Yhteensopivuus (kirjastot toimivat yhdessä)
- Tuotantovalmius (ei pelkkä prototypointi)

## Decision

TODO: Täydennä kun olet tehnyt valinnat ja perustelut:

| Komponentti | Valinta | Miksi? | Vaihtoehdot jotka hylättiin |
|-------------|---------|--------|----------------------------|
| ML-framework | scikit-learn | TODO | TODO |
| Experiment tracking | MLflow | TODO | TODO (W&B, Neptune) |
| Hyperparameter tuning | Optuna | TODO | TODO (GridSearch, Ray Tune) |
| Pipeline orchestration | Prefect | TODO | TODO (Airflow, Luigi) |
| Data validation | Pandera | TODO | TODO (Great Expectations) |
| API framework | FastAPI | TODO | TODO (Flask, Django) |
| Drift monitoring | Evidently AI | TODO | TODO (Alibi Detect) |

## Consequences

TODO: Mitä seurauksia valinnoilla on?
- Positiiviset:
- Negatiiviset:
- Riskit:

## Notes

Tämä on Architecture Decision Record (ADR). Dokumentoi tärkeät
tekniset päätökset ja niiden perustelut. Tulevaisuudessa kun
mietit "miksi tämä tehtiin näin?", vastaus löytyy täältä.

Lisää ADR jokaista merkittävää päätöstä varten:
- ADR-002: Datan tallennusmuoto (Parquet vs CSV vs SQLite)
- ADR-003: Model serving -strategia (REST vs gRPC vs batch)
- ADR-004: Monitorointistrategia (mitä mitataan, miten reagoidaan)
