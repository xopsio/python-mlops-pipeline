"""
VAIHE 2 - Tehtävä 2.1: Feature Pipeline
=========================================

TEHTÄVÄT:
---------

2.1 - Feature pipeline:
  - Toteuta build_feature_matrix(): rakentaa feature-matriisin yhdistetystä datasta
  - Generoi featuret:
    * Yrityksen ikä (vuosina rekisteröintipäivästä)
    * Toimialan koko (yritysten lukumäärä toimialalla)
    * Henkilöstömäärä / liikevaihto -suhde
    * Alueelliset muuttujat (postinumero, maakunta)
    * Aikasarjafeaturet jos dataa on useammalta vuodelta
  - Käytä scikit-learn Pipeline + ColumnTransformer

OPPIMISAIHEET:
--------------
- Numeeriset transformaatiot: StandardScaler, MinMaxScaler, log-transform, binning
- Kategoriset muuttujat: OneHotEncoder, LabelEncoder, target encoding
- Pipeline: ketjuta preprocessing + malli yhdeksi objektiksi
- ColumnTransformer: eri transformaatiot eri sarakkeille

VIHJEITÄ:
---------
- sklearn.pipeline.Pipeline ketjuttaa stepit
- sklearn.compose.ColumnTransformer soveltaa eri transformaatioita eri sarakkeisiin
- sklearn.preprocessing: StandardScaler, OneHotEncoder, LabelEncoder
- Mieti: mitkä featuret ovat numeerisia, mitkä kategorisia?
- Varo data leakagea: älä käytä test-datan tietoja feature engineeringissä

PARANNUS — PROFILING & PERFORMANCE:
  Pandas voi olla hidas suurilla dataseteillä. Opi profiloimaan:
    1. %timeit (Jupyter): mittaa yksittäisen solun suoritusaika
    2. memory_profiler: @profile-dekoraattori muistinkäytön mittaamiseen
       pip install memory-profiler
       python -m memory_profiler src/features.py
    3. Vältä iterrows()! Käytä vektorioperaatioita:
       HUONO:  for i, row in df.iterrows(): df.loc[i, 'new'] = row['a'] / row['b']
       HYVÄ:   df['new'] = df['a'] / df['b']
    4. .apply() on nopeampi kuin iterrows, mutta hitaampi kuin vectorized ops
    5. Suurella datalla: kokeile df.eval() ja df.query()

PARANNUS — NOTEBOOK → MODUULI:
  Kun teet EDA:ta notebookissa (notebooks/01_eda.ipynb), saatat kirjoittaa
  feature-koodia suoraan soluihin. Kun feature toimii:
    1. Siirrä funktio tänne (src/features.py)
    2. Kirjoita testi (tests/test_features.py)
    3. Korvaa notebook-solu importilla: from src.features import calculate_company_age
  Tämä on ammattilaisen workflow: explore → extract → test → commit.
"""

import pandas as pd
import numpy as np
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"


# --- Feature-funktiot ---

def calculate_company_age(df: pd.DataFrame) -> pd.Series:
    """
    Laskee yrityksen iän vuosina rekisteröintipäivästä.

    TODO:
        1. Hae nykyinen päivämäärä: pd.Timestamp.now()
        2. Laske erotus rekisteröintipäivään
        3. Muunna vuosiksi (timedelta -> vuodet)
        4. Käsittele puuttuvat päivämäärät
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def calculate_industry_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Laskee toimialakohtaiset featuret.

    TODO:
        1. Laske yritysten lukumäärä per toimiala (groupby + count)
        2. Laske toimialan keskimääräinen liikevaihto
        3. Laske toimialan mediaani henkilöstömäärä
        4. Yhdistä takaisin alkuperäiseen DataFrameen
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def calculate_ratio_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Laskee suhdelukufeaturet.

    TODO:
        1. Henkilöstömäärä / liikevaihto -suhde
        2. Liikevaihto / yrityksen ikä -suhde (kasvu)
        3. Käsittele nollalla jakaminen (np.where tai .replace(np.inf, np.nan))
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def encode_regional_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Koodaa alueelliset muuttujat.

    TODO:
        1. Postinumeron alkuosa (2 ensimmäistä numeroa) -> alue
        2. Maakunta-koodaus
        3. Päätä: one-hot vai label encoding? Miksi?
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def build_feature_matrix(
    df_companies: pd.DataFrame,
    df_industry: pd.DataFrame,
) -> pd.DataFrame:
    """
    Rakentaa lopullisen feature-matriisin kaikista lähteistä.

    Args:
        df_companies: Prosessoitu yritysdata
        df_industry: Toimialatilastot

    Returns:
        pd.DataFrame: Feature-matriisi mallinnusta varten

    TODO:
        1. Yhdistä datasetit (jos ei vielä yhdistetty)
        2. Kutsu calculate_company_age()
        3. Kutsu calculate_industry_features()
        4. Kutsu calculate_ratio_features()
        5. Kutsu encode_regional_features()
        6. Poista turhat sarakkeet (esim. raaka-ID:t, nimet)
        7. Käsittele puuttuvat arvot lopullisesti
        8. Palauta puhdas feature-matriisi
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_preprocessing_pipeline(
    numeric_features: list[str],
    categorical_features: list[str],
):
    """
    Luo scikit-learn preprocessing pipeline.

    Args:
        numeric_features: Lista numeeristen sarakkeiden nimistä
        categorical_features: Lista kategoristen sarakkeiden nimistä

    Returns:
        sklearn.compose.ColumnTransformer

    TODO:
        1. Importtaa: Pipeline, ColumnTransformer, StandardScaler, OneHotEncoder
        2. Määrittele numeerinen pipeline: [StandardScaler()] tai [SimpleImputer(), StandardScaler()]
        3. Määrittele kategorinen pipeline: [OneHotEncoder(handle_unknown="ignore")]
        4. Yhdistä ColumnTransformerilla
        5. Palauta ColumnTransformer-objekti
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def define_feature_lists() -> tuple[list[str], list[str]]:
    """
    Määrittelee numeeriset ja kategoriset feature-listat.

    Returns:
        Tuple: (numeric_features, categorical_features)

    TODO:
        1. Listaa kaikki numeeriset featuret (ikä, liikevaihto, henkilöstö, suhteet...)
        2. Listaa kaikki kategoriset featuret (toimiala, alue, yritysmuoto...)
        3. Varmista ettei listassa ole target-muuttujaa!
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Lataa prosessoitu data (pd.read_parquet)
        2. Rakenna feature-matriisi (build_feature_matrix)
        3. Tallenna feature-matriisi (data/processed/features.parquet)
        4. Tulosta: feature-matriisin koko, sarakkeet, perustilastot
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
