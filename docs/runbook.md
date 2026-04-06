# Runbook / Incident Response Playbook

## OPPIMISAIHEET
- Runbook = ennalta kirjoitetut ohjeet tuotanto-ongelmien ratkaisuun
- On-call -tilanteissa ei ole aikaa miettiä — seuraa runbookia
- Jokainen tuotanto-ongelma johtaa runbookin päivitykseen (postmortem → runbook)
- Severity-tasot määrittävät reagointinopeuden

## Severity-tasot

| Taso | Kuvaus | Reaktioaika | Esimerkki |
|------|--------|-------------|-----------|
| **SEV-1** | Palvelu ei toimi ollenkaan | < 15 min | API palauttaa 500 kaikille pyynnöille |
| **SEV-2** | Merkittävä toimintahäiriö | < 1h | Malli antaa selvästi vääriä ennusteita |
| **SEV-3** | Pieni häiriö, kiertotie olemassa | < 4h | Drift havaittu mutta malli toimii vielä |
| **SEV-4** | Ei vaikutusta käyttäjiin | Seuraava työpäivä | Yksi testi epäonnistuu CI:ssä |

---

## Ongelma 1: API ei vastaa (SEV-1)

### Oireet
- `/health` palauttaa 500 tai ei vastaa
- Prometheus: `up{job="market-intel-api"} == 0`

### Tarkistuslista
```bash
# 1. Tarkista onko kontti käynnissä
docker ps | grep market-intel

# 2. Tarkista lokit
docker logs market-intel-api --tail 100

# 3. Tarkista resurssit (CPU, muisti)
docker stats market-intel-api

# 4. Tarkista portti
curl -v http://localhost:8000/health

# 5. Jos kontti on kaatunut -> käynnistä uudelleen
docker restart market-intel-api
# TAI
docker compose down && docker compose up -d
```

### Juurisyyanalyysi
TODO: Täydennä kun kohtaat ensimmäisen tuotanto-ongelman:
- [ ] OOM (Out of Memory)?
- [ ] Malli ei lataudu?
- [ ] Riippuvuusvirhe?
- [ ] Portti varattu?

---

## Ongelma 2: Malli antaa vääriä ennusteita (SEV-2)

### Oireet
- Käyttäjäpalaute: "ennusteet eivät ole järkeviä"
- Monitoring: ml_score-jakauma muuttunut merkittävästi
- Drift-raportti: `drift_detected: true`

### Tarkistuslista
```bash
# 1. Tarkista mikä malli on ladattu
curl http://localhost:8000/model/info

# 2. Tarkista drift-raportti
make drift-report

# 3. Tarkista viimeisin training run
# mlflow ui -> vertaa metriikoita

# 4. Testaa ennuste tunnetulla syötteellä
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"business_id": "0112038-9", "company_form": "OY", "registration_date": "2005-03-15", "industry_code": "62010", "postcode": "00100"}'
# Vertaa odotettuun tulokseen
```

### Välitön toimenpide
```bash
# Rollback edelliseen malliversioon:
# 1. Etsi edellinen toimiva malli MLflowista
# 2. Päivitä model URI .env:ssä tai rekisterissä
# 3. Käynnistä API uudelleen
docker restart market-intel-api
```

### Pitkän aikavälin korjaus
TODO:
- [ ] Miksi drift tapahtui? Datan jakaumamuutos?
- [ ] Pitäisikö uudelleenkouluttaa?
- [ ] Pitäisikö lisätä uusia featureita?

---

## Ongelma 3: Data drift havaittu (SEV-3)

### Oireet
- Evidently-raportti: `dataset_drift: true`, `share_drifted_features > 0.3`
- Slack-hälytys (jos konfiguroitu)

### Tarkistuslista
```bash
# 1. Generoi tuore drift-raportti
make drift-report

# 2. Tarkista mitkä featuret ovat driftanneet
# Avaa reports/drift_report.html selaimessa

# 3. Analysoi: onko drift aito vai data-ongelma?
# - Onko API muuttunut?
# - Onko uusia toimialoja?
# - Onko kausivaihtelua?
```

### Päätöspuu
```
Drift havaittu
├── Featuret driftanneet MUTTA mallin tarkkuus OK
│   └── Seuraa tilannetta, ei toimenpiteitä vielä
├── Featuret driftanneet JA mallin tarkkuus laskenut
│   └── Käynnistä uudelleenkoulutus: make retrain
└── Vain yksi feature driftannut
    └── Tarkista: onko API muuttunut? Data-ongelma?
```

---

## Ongelma 4: CI/CD pipeline epäonnistuu (SEV-4)

### Oireet
- GitHub Actions: punainen rasti
- Sähköposti-ilmoitus

### Tarkistuslista
```
1. Avaa GitHub Actions -> epäonnistunut workflow
2. Lue virheilmoitus (yleensä viimeinen step)
3. Yleisimmät syyt:
   - [ ] Testi epäonnistuu -> korjaa testi tai koodi
   - [ ] Lint-virhe -> ruff format src/ tests/
   - [ ] Riippuvuusvirhe -> pip install -r requirements.txt
   - [ ] Docker build epäonnistuu -> tarkista Dockerfile
   - [ ] Flaky test -> aja uudelleen, jos toistuu -> korjaa
```

---

## Ongelma 5: MLflow ei toimi (SEV-3)

### Oireet
- `mlflow ui` ei käynnisty
- Training ei voi logata metriikoita

### Tarkistuslista
```bash
# 1. Tarkista onko portti 5000 varattu
# Windows:
netstat -ano | findstr :5000
# Linux:
lsof -i :5000

# 2. Tarkista mlruns/ -kansion oikeudet
ls -la mlruns/

# 3. Yritä käynnistää eri portissa
mlflow ui --port 5001

# 4. Jos tietokanta korruptoitunut:
# Varmuuskopioi mlruns/ -> poista -> aloita alusta
```

---

## Postmortem-template

Jokaisen SEV-1 tai SEV-2 ongelman jälkeen kirjoita postmortem:

```markdown
# Postmortem: [Ongelman kuvaus]
**Päivämäärä**: YYYY-MM-DD
**Severity**: SEV-X
**Kesto**: Xh Ymin (havaittu -> korjattu)

## Yhteenveto
Mitä tapahtui, yhdellä lauseella.

## Aikajana
- HH:MM - Ongelma havaittu
- HH:MM - Tutkinta aloitettu
- HH:MM - Juurisyy löydetty
- HH:MM - Korjaus tehty
- HH:MM - Palvelu palautunut

## Juurisyy
Miksi ongelma tapahtui?

## Korjaus
Mitä tehtiin ongelman korjaamiseksi?

## Toimenpiteet (estä toistuminen)
- [ ] Toimenpide 1
- [ ] Toimenpide 2

## Opittu
Mitä opimme tästä?
```

---

## Hyödyllisiä komentoja

```bash
# Docker
docker ps                           # Käynnissä olevat kontit
docker logs <container> --tail 50   # Viimeiset 50 lokirivit
docker stats                        # CPU/muisti reaaliajassa
docker exec -it <container> bash    # Shell konttiin

# API
curl http://localhost:8000/health    # Terveystarkistus
curl http://localhost:8000/metrics   # Prometheus-metriikat

# MLflow
mlflow ui --port 5000               # UI
mlflow models serve -m models/model.pkl -p 5001  # Serve malli

# DVC
dvc status                          # Onko pipeline ajan tasalla?
dvc repro                           # Aja pipeline uudelleen
dvc diff                            # Mitä muuttui?
```
