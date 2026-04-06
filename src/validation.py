"""
VAIHE 4 - Tehtävä 4.2: Data Validation
========================================

TEHTÄVÄT:
---------

4.2 - Data validation:
  - Määrittele odotukset:
    * Y-tunnuksen formaatti (regex: ^\\d{7}-\\d$)
    * Liikevaihto > 0
    * Ei puuttuvia pakollisia kenttiä
  - Toteuta schema validation Panderalla tai Great Expectationsilla
  - Pysäytä pipeline, jos data ei läpäise validointia

OPPIMISAIHEET:
--------------
- Pandera: DataFrameSchema, Column, Check
- Great Expectations: ExpectationSuite
- Schema validation vs data quality checks
- Data completeness, consistency, freshness

VIHJEITÄ:
---------
- pandera.DataFrameSchema({...})
- pandera.Column(dtype, checks=[...])
- pandera.Check.str_matches(r"regex")
- pandera.Check.greater_than(0)
- schema.validate(df) heittää SchemaError jos validointi epäonnistuu
"""

import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent


def create_raw_company_schema():
    """
    Luo Pandera-skeema raakadatan validointiin.

    Returns:
        pandera.DataFrameSchema

    TODO:
        1. Importtaa pandera (import pandera as pa)
        2. Määrittele sarakkeet ja niiden odotukset:
           - business_id: str, regex ^\\d{7}-\\d$
           - company_name: str, pituus > 0
           - industry_code: str, ei nullable
           - registration_date: datetime64[ns]
        3. Lisää DataFrame-tason tarkistukset:
           - Ei duplikaatteja business_id:ssä
        4. Palauta DataFrameSchema
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_processed_data_schema():
    """
    Luo Pandera-skeema prosessoidun datan validointiin.

    Returns:
        pandera.DataFrameSchema

    TODO:
        1. Laajenna raakadatan skeemaa
        2. Lisää numeeriset tarkistukset:
           - liikevaihto >= 0 (tai > 0?)
           - henkilöstömäärä >= 0
           - yrityksen ikä >= 0
        3. Lisää kategoristen muuttujien tarkistukset:
           - industry_code: sallitut arvot tai formaatti
        4. Palauta DataFrameSchema
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def create_feature_matrix_schema():
    """
    Luo Pandera-skeema feature-matriisin validointiin.

    Returns:
        pandera.DataFrameSchema

    TODO:
        1. Tarkista että kaikki odotetut featuret ovat läsnä
        2. Ei NaN-arvoja (feature-matriisi pitää olla täydellinen)
        3. Numeeriset featuret: oikealla arvoalueella
        4. Ei äärettömiä arvoja (np.inf)
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def validate_dataframe(df: pd.DataFrame, schema) -> tuple[bool, str]:
    """
    Validoi DataFrame skeemaa vasten.

    Returns:
        Tuple: (is_valid, error_message)

    TODO:
        1. Kutsu schema.validate(df)
        2. Catch pandera.errors.SchemaError
        3. Palauta (True, "") jos onnistuu
        4. Palauta (False, virheilmoitus) jos epäonnistuu
        5. Loggaa tulos
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def generate_data_quality_report(df: pd.DataFrame) -> dict:
    """
    Generoi data quality -raportti.

    Returns:
        dict: Raportti datan laadusta

    TODO:
        1. Laske jokaiselle sarakkeelle:
           - Puuttuvien arvojen osuus (%)
           - Uniikkien arvojen määrä
           - Duplikaattien määrä
        2. Laske kokonais-metriikat:
           - Completeness: (1 - puuttuvien osuus) * 100
           - Uniqueness: uniikkien rivien osuus
           - Rivien kokonaismäärä
        3. Palauta dict-muodossa
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def check_data_freshness(df: pd.DataFrame, max_age_days: int = 30) -> bool:
    """
    Tarkistaa onko data tarpeeksi tuoretta.

    TODO:
        1. Etsi viimeisin päivämäärä datasta
        2. Vertaa nykyiseen päivämäärään
        3. Jos data on vanhempaa kuin max_age_days -> palauta False
        4. Muuten -> palauta True
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Lataa raakadata
        2. Luo skeema
        3. Validoi
        4. Generoi data quality -raportti
        5. Tulosta tulokset
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
