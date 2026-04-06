# ADR-002: Datan tallennusmuoto

## Status
Proposed

## Context
Projekti käsittelee taulukkomuotoista dataa (yritystiedot, toimialatilastot).
Tarvitaan tallennusmuoto joka on:
- Nopea lukea/kirjoittaa
- Säilyttää datatyypit (datetime, int, float, string)
- Kompakti koko
- Yhteensopiva Pandas, DVC ja MLflow kanssa

## Decision

TODO: Täydennä kun olet testannut eri muotoja:

| Muoto | Koko (esim.) | Luku (ms) | Tyypit | Käyttötapaus |
|-------|-------------|-----------|--------|-------------|
| CSV | TODO | TODO | Ei säily | Ihmisluettava, debug |
| Parquet | TODO | TODO | Säilyy | Päämuoto, pipeline |
| JSON | TODO | TODO | Osittain | API-vastaukset, raakadata |

Vertailukokeilu:
```python
# TODO: Aja tämä kokeilu ja kirjaa tulokset yllä olevaan taulukkoon
import pandas as pd
import time

df = pd.read_parquet("data/processed/features.parquet")

# CSV
start = time.perf_counter()
df.to_csv("test.csv", index=False)
csv_write = time.perf_counter() - start

start = time.perf_counter()
df_csv = pd.read_csv("test.csv")
csv_read = time.perf_counter() - start

# Parquet
start = time.perf_counter()
df.to_parquet("test.parquet")
parquet_write = time.perf_counter() - start

start = time.perf_counter()
df_parquet = pd.read_parquet("test.parquet")
parquet_read = time.perf_counter() - start

# Vertaa: dtypes säilyvät?
print(df.dtypes == df_csv.dtypes)      # CSV: todennäköisesti False
print(df.dtypes == df_parquet.dtypes)   # Parquet: True
```

## Consequences

TODO: Dokumentoi kokeilun jälkeen
