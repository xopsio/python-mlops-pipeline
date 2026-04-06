"""
Testit: Data Validation (Vaihe 1 & 4)
=======================================

TEHTÄVÄ:
  - Kirjoita testit datan keräykselle, prosessoinnille ja validoinnille
  - Testaa sekä onnistuneet tapaukset (happy path) että virhetilanteet

OPPIMISAIHEET:
  - pytest: test functions, assert, parametrize
  - Testidatan luonti (fixtures, conftest.py)
  - Mocking: requests-kutsujen simulointi (unittest.mock.patch)
  - Parametrisoitu testaus: @pytest.mark.parametrize

VIHJEITÄ:
  - def test_funktio_nimi(): assert tulos == odotettu
  - @pytest.mark.parametrize("input,expected", [...])
  - from unittest.mock import patch, MagicMock
  - pytest.raises(Exception) virhetilanteen testaamiseen
"""

import pytest
import pandas as pd


class TestDataIngestion:
    """Testit data_ingestion.py -moduulille."""

    def test_fetch_companies_batch_returns_dataframe(self):
        """
        TODO:
            1. Mockaa requests.get palauttamaan esimerkkivastaus
            2. Kutsu fetch_companies_batch(["0112038-9"])
            3. Assertoi: tulos on DataFrame
            4. Assertoi: DataFrame ei ole tyhjä
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_fetch_companies_batch_handles_invalid_id(self):
        """
        TODO:
            1. Mockaa requests.get palauttamaan 404
            2. Kutsu fetch_companies_batch(["invalid-id"])
            3. Assertoi: tulos on tyhjä DataFrame (ei kaadu)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_fetch_companies_batch_handles_timeout(self):
        """
        TODO:
            1. Mockaa requests.get heittämään requests.exceptions.Timeout
            2. Assertoi: funktio käsittelee timeoutin eikä kaadu
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_fetch_companies_batch_empty_list(self):
        """
        TODO:
            1. Kutsu fetch_companies_batch([])
            2. Assertoi: tulos on tyhjä DataFrame
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestDataProcessing:
    """Testit datan prosessoinnille."""

    def test_process_company_data_removes_duplicates(self, sample_company_data):
        """
        TODO:
            1. Lisää duplikaattirivejä sample_company_data:an
            2. Kutsu process_company_data()
            3. Assertoi: ei duplikaatteja tuloksessa
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_process_company_data_handles_missing_values(self, sample_company_data):
        """
        TODO:
            1. Lisää NaN-arvoja sample_company_data:an
            2. Kutsu process_company_data()
            3. Assertoi: puuttuvat arvot käsitelty (ei NaN pakollisissa kentissä)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_process_company_data_correct_dtypes(self, sample_company_data):
        """
        TODO:
            1. Kutsu process_company_data(sample_company_data)
            2. Assertoi: registration_date on datetime
            3. Assertoi: numeeriset sarakkeet ovat numeerisia
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_merge_datasets_correct_join(self, sample_company_data, sample_industry_data):
        """
        TODO:
            1. Kutsu merge_datasets(sample_company_data, sample_industry_data)
            2. Assertoi: tulos sisältää sarakkeet molemmista DataFrameista
            3. Assertoi: rivimäärä on järkevä (ei räjähdä cartesian productiksi)
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestDataValidation:
    """Testit validation.py -moduulille (Vaihe 4)."""

    def test_valid_business_id_format(self):
        """
        TODO:
            1. Luo DataFrame validilla Y-tunnuksella (esim. "0112038-9")
            2. Validoi skeemaa vasten
            3. Assertoi: validointi onnistuu
        """
        raise NotImplementedError("Toteuta tämä testi!")

    @pytest.mark.parametrize("invalid_id", [
        "1234567",       # puuttuu tarkistusnumero
        "12345678-9",    # liian pitkä
        "ABCDEFG-1",     # kirjaimia
        "",              # tyhjä
        "123456-90",     # väärä formaatti
    ])
    def test_invalid_business_id_rejected(self, invalid_id):
        """
        TODO:
            1. Luo DataFrame virheellisellä Y-tunnuksella
            2. Validoi skeemaa vasten
            3. Assertoi: validointi epäonnistuu (SchemaError)
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_negative_revenue_rejected(self):
        """
        TODO:
            1. Luo DataFrame negatiivisella liikevaihdolla
            2. Validoi skeemaa vasten
            3. Assertoi: validointi epäonnistuu
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_missing_required_fields_rejected(self):
        """
        TODO:
            1. Luo DataFrame josta puuttuu pakollinen kenttä (esim. industry_code=NaN)
            2. Validoi skeemaa vasten
            3. Assertoi: validointi epäonnistuu
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_data_quality_report_completeness(self, sample_company_data):
        """
        TODO:
            1. Kutsu generate_data_quality_report(sample_company_data)
            2. Assertoi: raportti sisältää "completeness", "uniqueness"
            3. Assertoi: arvot ovat välillä 0-100
        """
        raise NotImplementedError("Toteuta tämä testi!")

    def test_data_freshness_check(self):
        """
        TODO:
            1. Luo DataFrame tuoreella datalla (tänään)
            2. Assertoi: check_data_freshness() palauttaa True
            3. Luo DataFrame vanhalla datalla (100 päivää sitten)
            4. Assertoi: check_data_freshness() palauttaa False
        """
        raise NotImplementedError("Toteuta tämä testi!")


class TestSaveLoad:
    """Testit datan tallentamiselle ja lataamiselle."""

    def test_save_and_load_parquet(self, sample_company_data, tmp_path):
        """
        TODO:
            1. Tallenna sample_company_data Parquet-muodossa tmp_path:iin
            2. Lataa takaisin: pd.read_parquet()
            3. Assertoi: DataFramet ovat identtiset (pd.testing.assert_frame_equal)
        """
        raise NotImplementedError("Toteuta tämä testi!")
