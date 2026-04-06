"""
PARANNUS: Data Contracts — Pipeline-vaiheiden väliset sopimukset
=================================================================

Data contract määrittelee TARKALLEEN mitä dataa pipeline-vaihe
tuottaa ja mitä seuraava vaihe odottaa saavansa. Jos sopimus rikotaan,
pipeline pysähtyy heti eikä virhe leviä eteenpäin.

OPPIMISAIHEET:
--------------
- Data contracts: tuottaja-kuluttaja -sopimus
- Schema evolution: miten skeema muuttuu ajan myötä
- Contract testing: testaa että data täyttää sopimuksen
- Fail fast: pysäytä pipeline heti jos data on väärää

MIKSI TÄMÄ ON TÄRKEÄÄ:
- Ilman sopimuksia bugi Vaiheessa 1 voi aiheuttaa mystisen virheen Vaiheessa 4
- Contracts tekevät rajapinnat eksplisiittisiksi: "tämä vaihe tuottaa X, seuraava odottaa X"
- Tuotannossa data muuttuu ajan myötä — contracts kertovat milloin jotain rikkoutuu

VIHJEITÄ:
---------
- Käytä Pandera DataFrameSchema tai Pydantic BaseModel
- Jokaisella pipeline-vaiheella on input-contract ja output-contract
- validate_contract(df, contract) -> heittää DataValidationError jos ei täsmää
"""

import pandas as pd
from dataclasses import dataclass, field


@dataclass
class ColumnContract:
    """
    Yksittäisen sarakkeen sopimus.

    TODO:
        1. Toteuta kentät:
           - name: str (sarakkeen nimi)
           - dtype: str (odotettu tyyppi: "int64", "float64", "object", "datetime64[ns]")
           - nullable: bool (saako sisältää NaN?)
           - min_value: float | None (numeeristen minimi)
           - max_value: float | None (numeeristen maksimi)
           - allowed_values: list | None (kategoristen sallitut arvot)
           - regex: str | None (merkkijonojen formaatti, esim. Y-tunnus)
    """
    name: str = ""
    dtype: str = "object"
    nullable: bool = False


@dataclass
class DataContract:
    """
    Kokonaisen DataFramen sopimus.

    TODO:
        1. Toteuta kentät:
           - name: str (sopimuksen nimi, esim. "raw_company_data")
           - version: str (sopimuksen versio, esim. "1.0")
           - columns: list[ColumnContract]
           - min_rows: int (vähimmäisrivimäärä)
           - max_rows: int | None
           - unique_columns: list[str] (sarakkeet joissa ei saa olla duplikaatteja)
    """
    name: str = ""
    version: str = "1.0"
    columns: list = field(default_factory=list)
    min_rows: int = 1


# --- Pipeline-vaiheiden contractit ---

def raw_company_contract() -> DataContract:
    """
    Contract: data_ingestion.py → features.py
    Mitä data_ingestion tuottaa ja features odottaa saavansa.

    TODO:
        1. Määrittele sarakkeet:
           - business_id: str, not null, regex=r"^\\d{7}-\\d$", unique
           - company_name: str, not null
           - company_form: str, nullable, allowed=["OY","OYJ","KY","AY","TMI"]
           - industry_code: str, not null, regex=r"^\\d{5}$"
           - registration_date: datetime64, not null
           - postcode: str, nullable
        2. min_rows: 10
        3. unique_columns: ["business_id"]
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def raw_industry_contract() -> DataContract:
    """
    Contract: data_ingestion.py → features.py (toimialadata)

    TODO:
        1. Määrittele sarakkeet:
           - industry_code: str, not null, unique
           - industry_name: str, not null
           - company_count: int, not null, min=0
           - avg_revenue: float, not null, min=0
           - avg_employees: float, not null, min=0
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def feature_matrix_contract() -> DataContract:
    """
    Contract: features.py → training.py
    Feature-matriisin sopimus.

    TODO:
        1. Määrittele: kaikki sarakkeet numeerisia (preprocessing jälkeen)
        2. Ei NaN-arvoja (imputation tehty)
        3. Ei inf-arvoja
        4. min_rows: 50
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def prediction_input_contract() -> DataContract:
    """
    Contract: API input → model.predict()

    TODO:
        1. Määrittele API:n kautta tulevien pyyntöjen skeema
        2. Tämän pitää vastata FastAPI:n Pydantic-skeemaa
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Validointi ---

def validate_contract(df: pd.DataFrame, contract: DataContract) -> bool:
    """
    Validoi DataFrame contractia vasten.

    Args:
        df: Tarkistettava DataFrame
        contract: Sopimus jota vasten tarkistetaan

    Returns:
        bool: True jos contract täyttyy

    Raises:
        DataValidationError: Jos contract ei täyty

    TODO:
        1. Tarkista rivimäärä: len(df) >= contract.min_rows
        2. Tarkista sarakkeet: kaikki contract.columns löytyvät df:stä
        3. Tarkista datatyypit: df[col].dtype == expected
        4. Tarkista nullable: ei NaN:ia jos nullable=False
        5. Tarkista min/max: df[col].between(min, max).all()
        6. Tarkista unique: ei duplikaatteja unique_columns:issa
        7. Jos mikään tarkistus epäonnistuu:
           raise DataValidationError(
               f"Contract '{contract.name}' violated",
               failed_checks=[...],
           )
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def validate_no_nan(df: pd.DataFrame, columns: list[str] = None):
    """
    Tarkistaa ettei DataFrame sisällä NaN-arvoja.

    TODO:
        1. Jos columns annettu: tarkista vain ne sarakkeet
        2. Muuten: tarkista kaikki
        3. Palauta True tai raise DataValidationError
    """
    raise NotImplementedError("Toteuta tämä funktio!")


def validate_no_inf(df: pd.DataFrame, columns: list[str] = None):
    """
    Tarkistaa ettei DataFrame sisällä inf/-inf -arvoja.

    TODO:
        1. numpy.isinf() numeerisille sarakkeille
        2. Palauta True tai raise DataValidationError
    """
    raise NotImplementedError("Toteuta tämä funktio!")


# --- Main ---

def main():
    """
    TODO:
        1. Luo kaikki contractit
        2. Tulosta yhteenveto: contract nimi, sarakkeiden määrä, versio
        3. Jos data on saatavilla: validoi se
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
