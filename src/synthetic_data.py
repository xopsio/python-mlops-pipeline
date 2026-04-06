"""
PARANNUS: Synteettinen data fallback
======================================

Kun PRH/StatFin API:t ovat alhaalla, hitaita tai haluat testata nopeasti,
käytä synteettistä dataa joka simuloi oikeaa dataa realistisesti.

OPPIMISAIHEET:
--------------
- Synteettisen datan generointi: numpy random, faker
- Realistisen datan simulointi: jakaumat, korrelaatiot
- Seed-arvot toistettavuuden vuoksi (np.random.seed)
- Miksi synteettinen data on tärkeä: testaus, kehitys, CI/CD

MIKSI TÄMÄ ON TÄRKEÄÄ:
- API:t kaatuvat, ovat hitaita tai rate-limitoituja
- CI/CD-putkessa et voi luottaa ulkoisiin API:hin
- Kehitystyössä nopea iteraatio vaatii välitöntä dataa
- Testit tarvitsevat deterministisen datan (seed!)

SYNTEETTISEN DATAN POLITIIKKA (ks. docs/target_definition.md):
--------------------------------------------------------------
SALLITTU:
  - Kehitys ja lokaali testaus
  - Pipeline smoke testit ja CI
  - Load testing ja suorituskykymittaus
  - Fallback-demo kun API:t eivät ole saatavilla
  - Synteettisten labelien (closed_within_24_months) generointi testaukseen

KIELLETTY:
  - Tuotantomallin koulutus synteettisellä datalla
  - Tuotanto-evaluointi tai raportointi synteettisellä datalla
  - Business-arvon mittaaminen synteettisellä datalla

MERKINTÄ:
  - Synteettinen data PITÄÄ aina merkitä: data_source="synthetic"
  - MLflow-tagissa: synthetic_data=true
  - API-vastauksessa: data_source-kenttä

VIHJEITÄ:
---------
- np.random.default_rng(seed=42) -> toistettava satunnaisluku
- np.random.choice() -> kategoristen arvojen generointi
- pd.date_range() -> päivämäärien generointi
- Tutki oikean datan jakaumia (EDA) ja simuloi ne
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime, timedelta


PROJECT_ROOT = Path(__file__).parent.parent

# Realistiset vakioarvot
SAMPLE_INDUSTRY_CODES = [
    "01110", "10710", "25620", "26100", "41200",
    "46510", "47111", "56101", "62010", "62020",
    "68209", "69101", "70220", "71121", "73111",
    "82110", "85599", "86210", "93110", "96021",
]

SAMPLE_INDUSTRY_NAMES = {
    "01110": "Viljakasvien viljely",
    "10710": "Leivän valmistus",
    "25620": "Metallin työstö",
    "26100": "Elektronisten komponenttien valmistus",
    "41200": "Asuin- ja muiden rakennusten rakentaminen",
    "46510": "Tietokoneiden tukkukauppa",
    "47111": "Isot supermarketit",
    "56101": "Ravintolat",
    "62010": "Ohjelmistojen suunnittelu ja valmistus",
    "62020": "Atk-laitteisto- ja ohjelmistokonsultointi",
    "68209": "Muiden kiinteistöjen vuokraus ja hallinta",
    "69101": "Kirjanpito- ja tilinpäätöspalvelu",
    "70220": "Muu liikkeenjohdon konsultointi",
    "71121": "Rakennetekninen palvelu",
    "73111": "Mainostoimistot",
    "82110": "Yhdistetyt toimistopalvelut",
    "85599": "Muualla luokittelematon koulutus",
    "86210": "Terveyskeskus- ja vastaavat yleislääkäripalvelut",
    "93110": "Urheilulaitosten toiminta",
    "96021": "Parturi- ja kampaamopalvelut",
}

SAMPLE_COMPANY_FORMS = ["OY", "OYJ", "KY", "AY", "TMI"]
SAMPLE_REGIONS = ["01", "02", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "16", "17", "18", "19"]


def generate_business_id(rng: np.random.Generator) -> str:
    """
    Generoi realistinen Y-tunnus (EI oikea, mutta oikean muotoinen).

    TODO:
        1. Generoi 7-numeroinen satunnaisluku: rng.integers(1000000, 9999999)
        2. Laske tarkistenumero (0-9): rng.integers(0, 10)
        3. Palauta muodossa "1234567-8"
        4. BONUS: Toteuta oikea tarkistenumeron laskenta
           (kerroin 7,9,10,5,8,4,2 -> modulo 11)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def generate_company_data(
    n_companies: int = 200,
    seed: int = 42,
) -> pd.DataFrame:
    """
    Generoi synteettistä yritystietoa joka simuloi PRH-dataa.

    Args:
        n_companies: Generoitavien yritysten määrä
        seed: Satunnaislukugeneraattorin seed (toistettavuus!)

    Returns:
        pd.DataFrame: Synteettinen yritysdata

    TODO:
        1. Luo rng: np.random.default_rng(seed)
        2. Generoi sarakkeet:
           - business_id: generate_business_id() jokaiselle
           - company_name: f"Yritys {i} Oy" tai realistisempia nimiä
           - company_form: np.random.choice(SAMPLE_COMPANY_FORMS, p=[0.7, 0.05, 0.1, 0.05, 0.1])
           - industry_code: np.random.choice(SAMPLE_INDUSTRY_CODES)
           - registration_date: satunnainen päivämäärä 1990-2024 väliltä
             * pd.to_datetime(rng.integers(start, end, size=n), unit="D", origin="1970-01-01")
           - postcode: f"{rng.integers(10, 99):02d}{rng.integers(100, 999):03d}"
        3. Luo DataFrame
        4. Varmista: ei duplikaatti business_id:tä
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def generate_industry_statistics(seed: int = 42) -> pd.DataFrame:
    """
    Generoi synteettistä toimialatilastoa joka simuloi StatFin-dataa.

    Args:
        seed: Satunnaislukugeneraattorin seed

    Returns:
        pd.DataFrame: Synteettinen toimialatilasto

    TODO:
        1. Luo rng: np.random.default_rng(seed)
        2. Generoi rivi jokaiselle SAMPLE_INDUSTRY_CODES:n toimialalle:
           - industry_code: toimialakoodi
           - industry_name: SAMPLE_INDUSTRY_NAMES[code]
           - company_count: rng.integers(100, 10000)
           - avg_revenue: rng.lognormal(mean=12, sigma=1.5) (log-normaalijakauma!)
           - median_revenue: avg_revenue * rng.uniform(0.3, 0.8)
           - avg_employees: rng.lognormal(mean=2, sigma=1.5)
           - total_revenue: avg_revenue * company_count
        3. Luo DataFrame
        4. Varmista: arvot ovat järkeviä (positiivisia, realistisia)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def generate_financial_data(
    business_ids: list[str],
    n_years: int = 5,
    seed: int = 42,
) -> pd.DataFrame:
    """
    Generoi synteettistä taloudellista dataa aikasarjana.

    TODO:
        1. Jokaiselle yritykselle ja vuodelle:
           - revenue: lognormaali-jakaumasta, kasvutrendi
           - employee_count: positiivinen kokonaisluku
           - profit_margin: normaalijakaumasta (mean=0.05, std=0.1)
        2. Lisää realistisia patterneja:
           - Kasvuyritykset: liikevaihto kasvaa vuosittain
           - Vakaat yritykset: liikevaihto vaihtelee ±10%
           - Taantuvat yritykset: liikevaihto laskee
        3. Lisää puuttuvia arvoja satunnaisesti (realistista!)
           - ~5% NaN revenue, ~10% NaN employee_count
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def generate_drift_data(
    reference_data: pd.DataFrame,
    drift_columns: list[str] = None,
    drift_magnitude: float = 2.0,
    seed: int = 123,
) -> pd.DataFrame:
    """
    Generoi dataa jossa on tarkoituksellinen drift (monitoroinnin testaamiseen).

    Args:
        reference_data: Alkuperäinen data johon verrataan
        drift_columns: Sarakkeet joihin drift lisätään (None = kaikki numeeriset)
        drift_magnitude: Driftin voimakkuus (kerrottava std)
        seed: Seed

    TODO:
        1. Kopioi reference_data
        2. Valituille sarakkeille: lisää shift (mean + drift_magnitude * std)
        3. Tai muuta jakaumaa: vaihda normaali -> skewed
        4. Palauta "driftannut" data
        5. Tätä käytetään testatessa drift-monitorointia (Vaihe 6)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def get_data(use_synthetic: bool = False, **kwargs) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Universaali data-funktio: oikea API tai synteettinen.

    TODO:
        1. Jos use_synthetic=True TAI ympäristömuuttuja SYNTHETIC_DATA=true:
           -> generate_company_data(), generate_industry_statistics()
        2. Muuten:
           -> data_ingestion.fetch_companies_batch(), data_ingestion.fetch_industry_statistics()
        3. Jos API-kutsu epäonnistuu -> fallback synteettiseen dataan + loggaa varoitus
        4. Palauta (company_data, industry_data)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Generoi synteettinen data
        2. Tallenna data/raw/ -kansioon (synthetic_companies.parquet, synthetic_industry.parquet)
        3. Tulosta yhteenveto: rivimäärät, sarakkeet, perustilastot
        4. Vertaa: näyttääkö realistiselta?
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
