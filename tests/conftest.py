"""
Pytest-konfiguraatio ja jaetut fixturet.

TEHTÄVÄ:
  - Toteuta fixturet joita testit tarvitsevat
  - Fixturet tarjoavat testidataa ja -konfiguraatiota

OPPIMISAIHEET:
  - pytest fixtures: @pytest.fixture
  - scope: function, class, module, session
  - conftest.py: jaetut fixturet kaikille testeille
  - tmp_path: pytest:n väliaikaiskansio

VIHJEITÄ:
  - @pytest.fixture(scope="session") -> luodaan kerran koko testiajoon
  - @pytest.fixture(scope="function") -> luodaan joka testille erikseen
  - yield: setup + teardown samassa fixturessa
"""

import pytest
import pandas as pd
import numpy as np


@pytest.fixture(scope="session")
def sample_company_data() -> pd.DataFrame:
    """
    Palauttaa esimerkkidataa testaamiseen.

    TODO:
        1. Luo pieni DataFrame (5-10 riviä) joka simuloi yritystietoja
        2. Sarakkeet: business_id, company_name, industry_code,
           registration_date, employee_count, revenue
        3. Sisällytä myös "huonoa" dataa: puuttuvia arvoja, duplikaatteja
        4. Palauta DataFrame
    """
    raise NotImplementedError("Toteuta tämä fixture!")


@pytest.fixture(scope="session")
def sample_industry_data() -> pd.DataFrame:
    """
    Palauttaa esimerkki toimialadataa.

    TODO:
        1. Luo pieni DataFrame toimialatilastoista
        2. Sarakkeet: industry_code, industry_name, avg_revenue,
           avg_employees, company_count
        3. Palauta DataFrame
    """
    raise NotImplementedError("Toteuta tämä fixture!")


@pytest.fixture(scope="session")
def sample_feature_matrix() -> tuple[pd.DataFrame, pd.Series]:
    """
    Palauttaa esimerkki feature-matriisin ja targetin.

    TODO:
        1. Luo X: DataFrame numeerisilla ja kategorisilla sarakkeilla
        2. Luo y: Series (target-muuttuja)
        3. Palauta (X, y)
    """
    raise NotImplementedError("Toteuta tämä fixture!")


@pytest.fixture
def sample_prediction_input() -> dict:
    """
    Palauttaa esimerkki API-inputin.

    TODO:
        1. Palauta dict joka vastaa CompanyInput-skeemaa:
           {
               "business_id": "0112038-9",
               "company_form": "OY",
               "registration_date": "2005-03-15",
               "industry_code": "26100",
               "postcode": "02610",
           }
    """
    raise NotImplementedError("Toteuta tämä fixture!")


@pytest.fixture
def clean_company_data(sample_company_data) -> pd.DataFrame:
    """
    Palauttaa puhdistetun yritystiedon (ilman duplikaatteja ja puuttuvia arvoja).

    TODO:
        1. Ota sample_company_data
        2. Poista duplikaatit ja puuttuvat arvot
        3. Palauta puhdas DataFrame
    """
    raise NotImplementedError("Toteuta tämä fixture!")
