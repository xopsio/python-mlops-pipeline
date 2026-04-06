# Deployment Strategies — Mallin käyttöönottostrategiat

## OPPIMISAIHEET
- Tuotannossa mallia ei koskaan "vain vaihdeta" — se on riskialtista
- Eri strategiat vähentävät riskiä eri tavoin
- Oikea strategia riippuu: käyttäjämäärä, riskin sietokyky, infrastruktuuri

---

## 1. Big Bang (yksinkertaisin, riskialttein)

```
v1 ──────────X
              v2 ──────────────
```

- **Miten**: Vaihda vanha malli uuteen kerralla
- **Riski**: Jos uusi malli on huono, KAIKKI käyttäjät kärsivät
- **Milloin**: Kehitysvaiheessa, ei oikeita käyttäjiä
- **Rollback**: Vaihda takaisin vanhaan malliin manuaalisesti

```bash
# Esimerkki: vaihda malli MLflow Model Registryssä
# mlflow.register_model("runs:/NEW_RUN_ID/model", "market-intel-closure-risk")
# -> käynnistä API uudelleen
```

---

## 2. Blue-Green Deployment

```
Blue  (v1) ──────────────[traffic]────X
Green (v2) ──[test]──────[traffic]────────
```

- **Miten**: Pidä molemmat versiot käynnissä, vaihda liikenne kerralla
- **Etu**: Nopea rollback (vaihda liikenne takaisin)
- **Riski**: Hetkellinen "kaikki tai ei mitään"
- **Infra**: Load balancer (Nginx, Traefik)

```yaml
# docker-compose esimerkki:
# services:
#   api-blue:
#     image: market-intel-api:v1
#     ports: ["8001:8000"]
#   api-green:
#     image: market-intel-api:v2
#     ports: ["8002:8000"]
#   nginx:
#     # Ohjaa liikenne blue -> green
```

---

## 3. Canary Deployment (suositeltu tuotantoon)

```
v1 ──────[90%]────[70%]────[0%]──X
v2 ──────[10%]────[30%]────[100%]───
```

- **Miten**: Ohjaa pieni osa liikenteestä uuteen malliin, kasvata asteittain
- **Etu**: Jos uusi malli on huono, vain pieni osa käyttäjistä kärsii
- **Seuranta**: Vertaa metriikoita (latenssi, virhemäärä, tarkkuus) v1 vs v2
- **Rollback**: Ohjaa kaikki liikenne takaisin v1:lle

```python
# Yksinkertainen canary-logiikka API:ssa:
# import random
#
# def predict(input_data):
#     if random.random() < CANARY_PERCENTAGE:  # esim. 0.1 = 10%
#         result = canary_model.predict(input_data)
#         log_prediction(model="canary", result=result)
#     else:
#         result = production_model.predict(input_data)
#         log_prediction(model="production", result=result)
#     return result
```

---

## 4. Shadow Mode (turvallisin)

```
v1 ──────[100% traffic]──────────
v2 ──────[0% traffic, vain loggaus]──
```

- **Miten**: Uusi malli saa samat inputit, mutta sen tuloksia EI palauteta käyttäjälle
- **Etu**: Nolla riskiä käyttäjille, kerää reaalimaailman dataa
- **Käyttö**: Vertaa v1 vs v2 tuloksia offline-analyysissa
- **Haaste**: Vaatii lisäresursseja (kaksi mallia ajetaan rinnakkain)

```python
# Shadow mode API:ssa:
# async def predict(input_data):
#     # Tuotantomalli: palauta tämä
#     production_result = production_model.predict(input_data)
#
#     # Shadow-malli: loggaa mutta ÄLÄ palauta
#     try:
#         shadow_result = shadow_model.predict(input_data)
#         logger.info("shadow_prediction",
#             production=production_result,
#             shadow=shadow_result,
#             agreement=(production_result == shadow_result),
#         )
#     except Exception:
#         logger.warning("shadow_model_failed")
#
#     return production_result
```

---

## 5. A/B Testing

```
v1 ──────[Ryhmä A: 50%]──────────
v2 ──────[Ryhmä B: 50%]──────────
```

- **Miten**: Käyttäjät jaetaan ryhmiin, jokaiselle oma malli
- **Etu**: Tilastollisesti merkitsevä vertailu
- **Ero canaryyn**: Canary = varovaisuus, A/B = hypoteesin testaus
- **Vaatii**: Käyttäjäkohtainen assignment (ei satunnainen per pyyntö)

```python
# A/B assignment:
# def get_model_for_user(user_id: str) -> Model:
#     # Deterministinen: sama käyttäjä saa aina saman mallin
#     if hash(user_id) % 100 < 50:
#         return model_a
#     return model_b
```

---

## Vertailu

| Strategia | Riski | Rollback-nopeus | Kompleksisuus | Käyttötapaus |
|-----------|-------|-----------------|---------------|-------------|
| Big Bang | Korkea | Hidas | Matala | Kehitys |
| Blue-Green | Keskitaso | Nopea | Keskitaso | Staging |
| Canary | Matala | Nopea | Korkea | Tuotanto |
| Shadow | Nolla | Ei tarvetta | Korkea | Ennen tuotantoa |
| A/B Testing | Keskitaso | Keskitaso | Korkea | Optimointi |

## TODO: Harjoitus

1. Toteuta yksinkertainen canary-logiikka `api/app.py`:ssa
2. Lisää loggaus: kumpi malli vastasi, mitä se palautti
3. Analysoi lokit: onko uusi malli parempi?
4. Kirjoita ADR (docs/adr/) siitä mikä strategia sopii tähän projektiin
