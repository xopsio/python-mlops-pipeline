"""
VAIHE 1 - Tehtävä 1.1 & 1.2: Raakadatan keräys ja prosessointi
================================================================

TEHTÄVÄT:
---------

1.1 - Raakadatan keräys:
  - Toteuta fetch_companies_batch(): hae yritystietoja PRH:n avoimesta API:sta
    * API endpoint: https://avoindata.prh.fi/opendata-ytj-api/v3/companies
    * Parametri: businessId (Y-tunnus)
    * Käytä requests-kirjastoa, käsittele HTTP-virheet ja timeoutit
    * Palauta pd.DataFrame käyttäen pd.json_normalize()
  
  - Toteuta fetch_industry_statistics(): hae toimialatilastoja StatFin API:sta
    * API endpoint: https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin/
    * Hae liikevaihto ja henkilöstömäärä toimialoittain
    * StatFin API käyttää JSON-POST -kyselyitä (tutki dokumentaatiota)
  
  - Tallenna raakadata data/raw/ -kansioon (JSON tai CSV)

1.2 - Pandas-pohjainen datan prosessointi:
  - Toteuta process_company_data(): lataa ja puhdista yritysdata
    * Käsittele puuttuvat arvot (NaN)
    * Poista duplikaatit
    * Korjaa datatyypit (päivämäärät, numerot)
  
  - Toteuta merge_datasets(): yhdistä PRH-data ja StatFin-data
    * Käytä pd.merge() tai pd.DataFrame.join()
    * Valitse oikea join-tyyppi (inner, left, outer?)
    * Mieti: mikä on yhdistävä avain?
  
  - Tallenna prosessoitu data data/processed/ -kansioon Parquet-muodossa
    * Käytä df.to_parquet()

VIHJEITÄ:
---------
- requests.get(url, params={...}, timeout=10)
- pd.json_normalize() purkaa sisäkkäisen JSON:n taulukoksi
- Parquet on tehokas taulukkomuoto: pienempi koko, nopeampi luku, tyypit säilyvät
- Muista error handling: mitä jos API palauttaa 404 tai 500?

API-DOKUMENTAATIO:
- PRH: https://avoindata.prh.fi/ytj.html
- StatFin: https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin/

ESIMERKKEJÄ Y-TUNNUKSISTA TESTAAMISEEN:
- 0112038-9 (Nokia Oyj)
- 0861005-1 (Kone Oyj)
- 1553672-7 (Supercell Oy)
- 2299254-8 (Wolt Enterprises Oy)
- 0116323-1 (UPM-Kymmene Oyj)

PARANNUS — ERROR HANDLING:
  Käytä custom exceptioita (src/exceptions.py) yleisen Exception:n sijaan:
    from src.exceptions import APIError, APITimeoutError, DataValidationError
    try:
        resp = requests.get(url, timeout=settings.api_timeout_seconds)
    except requests.exceptions.Timeout:
        raise APITimeoutError(f"Timeout: {url}", url=url)
    except requests.exceptions.ConnectionError:
        raise APIError(f"Connection failed: {url}", url=url)

PARANNUS — KONFIGURAATIO:
  Älä kovakoodaa URL:ja ja arvoja! Käytä src/config.py:n Settings-luokkaa:
    from src.config import get_settings
    settings = get_settings()
    url = f"{settings.prh_api_base_url}/companies"
    timeout = settings.api_timeout_seconds

PARANNUS — ASYNC/RINNAKKAISUUS:
  Synkroninen requests on hidas batch-operaatioissa. Kokeile myöhemmin:
    Vaihtoehto A: concurrent.futures.ThreadPoolExecutor
      from concurrent.futures import ThreadPoolExecutor, as_completed
      with ThreadPoolExecutor(max_workers=5) as executor:
          futures = {executor.submit(fetch_one, bid): bid for bid in business_ids}
          for future in as_completed(futures):
              result = future.result()
    Vaihtoehto B: aiohttp (async HTTP)
      import aiohttp, asyncio
      async with aiohttp.ClientSession() as session:
          tasks = [fetch_one_async(session, bid) for bid in business_ids]
          results = await asyncio.gather(*tasks, return_exceptions=True)

PARANNUS — SYNTHETIC DATA FALLBACK:
  Jos API ei toimi, käytä synteettistä dataa:
    from src.synthetic_data import get_data
    company_df, industry_df = get_data(use_synthetic=True)
"""

import pandas as pd
import requests
from pathlib import Path


# PARANNUS: Käytä config.py:n asetuksia kovakoodattujen arvojen sijaan
# from src.config import get_settings
# settings = get_settings()

PROJECT_ROOT = Path(__file__).parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"


# --- Tehtävä 1.1: Raakadatan keräys ---

def fetch_companies_batch(business_ids: list[str]) -> pd.DataFrame:
    """
    Hakee usean yrityksen tiedot PRH API:sta ja palauttaa DataFramena.

    Args:
        business_ids: Lista Y-tunnuksia (esim. ["0112038-9", "0861005-1"])

    Returns:
        pd.DataFrame: Yritysten tiedot taulukkomuodossa

    TODO:
        1. Iteroi business_ids-listan yli
        2. Tee HTTP GET -pyyntö jokaiselle Y-tunnukselle
        3. Käsittele vastaus: tarkista status_code
        4. Kerää onnistuneet vastaukset listaan
        5. Käytä pd.json_normalize() muuntaaksesi JSON -> DataFrame
        6. Lisää virheenkäsittely (try/except) timeouteille ja HTTP-virheille
        7. Lisää pieni viive pyyntöjen väliin (time.sleep) API:n kuormituksen välttämiseksi
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def fetch_industry_statistics() -> pd.DataFrame:
    """
    Hakee toimialatilastoja StatFin API:sta.

    Returns:
        pd.DataFrame: Toimialatilastot (liikevaihto, henkilöstömäärä toimialoittain)

    TODO:
        1. Tutki StatFin API:n dokumentaatio: https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin/
        2. Valitse sopiva tilastotaulukko (esim. yritysrekisterin vuositilasto)
        3. Muodosta JSON-muotoinen kysely (StatFin käyttää POST-pyyntöjä)
        4. Lähetä pyyntö ja parsii vastaus DataFrameksi
        5. Valitse relevantit sarakkeet
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def save_raw_data(df: pd.DataFrame, filename: str) -> Path:
    """
    Tallentaa raakadatan data/raw/ -kansioon.

    TODO:
        1. Varmista että data/raw/ -kansio on olemassa (Path.mkdir)
        2. Tallenna DataFrame CSV- tai JSON-muodossa
        3. Palauta tiedostopolku
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Tehtävä 1.2: Datan prosessointi ---

def process_company_data(df_raw: pd.DataFrame) -> pd.DataFrame:
    """
    Puhdistaa ja prosessoi raakadatan.

    TODO:
        1. Poista duplikaattirivit (df.drop_duplicates)
        2. Käsittele puuttuvat arvot:
           - Mitkä sarakkeet ovat pakollisia? -> pudota rivit joista puuttuu
           - Mitkä voi täyttää oletusarvolla? -> df.fillna()
        3. Korjaa datatyypit:
           - Päivämäärät: pd.to_datetime()
           - Numerot: pd.to_numeric()
           - Kategoriat: .astype("category")
        4. Standardisoi sarakkeiden nimet (snake_case)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def merge_datasets(df_companies: pd.DataFrame, df_industry: pd.DataFrame) -> pd.DataFrame:
    """
    Yhdistää yritysdata ja toimialatilastot.

    TODO:
        1. Tunnista yhdistävä avain (esim. toimialakoodi)
        2. Valitse oikea merge-tyyppi (inner/left/outer)
        3. Tee yhdistäminen: pd.merge(df_companies, df_industry, on=..., how=...)
        4. Tarkista tuloksen laatu: montako riviä jäi yhdistymättä?
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def save_processed_data(df: pd.DataFrame, filename: str) -> Path:
    """
    Tallentaa prosessoidun datan Parquet-muodossa.

    TODO:
        1. Varmista että data/processed/ -kansio on olemassa
        2. Tallenna df.to_parquet()
        3. Palauta tiedostopolku
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    Suorittaa koko data pipeline -prosessin.

    TODO:
        1. Määrittele lista Y-tunnuksia
        2. Hae yritysdata (fetch_companies_batch)
        3. Hae toimialatilastot (fetch_industry_statistics)
        4. Tallenna raakadata (save_raw_data)
        5. Prosessoi data (process_company_data)
        6. Yhdistä datasetit (merge_datasets)
        7. Tallenna prosessoitu data (save_processed_data)
        8. Tulosta yhteenveto: montako yritystä, montako saraketta, datan koko
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
