"""
PARANNUS: Simple Feature Store — Lokaali feature-välimuisti
=============================================================

Feature store tallentaa lasketut featuret välimuistiin niin ettei
niitä tarvitse laskea uudelleen jokaisella API-pyynnöllä tai
training-runilla.

OPPIMISAIHEET:
--------------
- Feature store -konsepti: keskitetty paikka featureille
- Offline vs online features:
  * Offline: lasketaan batchina (esim. yöllä), käytetään koulutuksessa
  * Online: haetaan reaaliajassa API-pyynnössä, matala latenssi
- Feature freshness: kuinka tuoretta dataa tarvitaan?
- Point-in-time correctness: ei tulevaisuuden tietoa (data leakage!)

TUOTANTO-FEATURE STORET:
- Feast (open source): feast.dev
- Tecton (managed): tecton.ai
- Hopsworks: hopsworks.ai
- AWS SageMaker Feature Store
- Vertex AI Feature Store (GCP)

Tässä moduulissa toteutetaan YKSINKERTAINEN lokaali feature store
joka tallentaa featuret Parquet-tiedostoihin. Tuotannossa tämä
korvattaisiin oikealla feature storella (Feast tms.).

VIHJEITÄ:
---------
- Offline: tallenna Parquet-tiedostoihin (nopea, tyyppiturva)
- Online: tallenna dict/cache (nopea haku business_id:llä)
- TTL (Time To Live): featuret vanhenevat tietyn ajan jälkeen
- Versionointi: eri feature-skeemoja eri ajankohtina
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime, timedelta
from dataclasses import dataclass, field


PROJECT_ROOT = Path(__file__).parent.parent
FEATURE_STORE_DIR = PROJECT_ROOT / "data" / "feature_store"


@dataclass
class FeatureMetadata:
    """
    Feature-setin metadata.

    TODO:
        1. Toteuta kentät:
           - name: str (feature-setin nimi, esim. "company_features_v1")
           - version: str (esim. "1.0")
           - created_at: datetime
           - updated_at: datetime
           - num_features: int (sarakkeiden määrä)
           - num_entities: int (rivien määrä)
           - ttl_hours: int (kuinka kauan featuret ovat voimassa)
           - source: str (mistä data tuli, esim. "data_ingestion + features")
    """
    name: str = ""
    version: str = "1.0"
    created_at: datetime = field(default_factory=datetime.now)
    ttl_hours: int = 24


class SimpleFeatureStore:
    """
    Yksinkertainen lokaali feature store.

    Tallentaa featuret Parquet-tiedostoihin ja tarjoaa
    online-haun business_id:llä.

    TODO:
        1. Toteuta __init__: luo FEATURE_STORE_DIR jos ei ole
        2. Toteuta save_features: tallenna DataFrame + metadata
        3. Toteuta load_features: lataa offline featuret
        4. Toteuta get_online_features: hae yhden yrityksen featuret (nopea)
        5. Toteuta is_fresh: tarkista onko data vielä tuoretta (TTL)
        6. Toteuta list_feature_sets: listaa kaikki tallennetut feature-setit
    """

    def __init__(self, store_dir: Path = FEATURE_STORE_DIR):
        """
        TODO:
            1. self.store_dir = store_dir
            2. self.store_dir.mkdir(parents=True, exist_ok=True)
            3. self._online_cache = {}  # In-memory cache online-hakua varten
        """
        raise NotImplementedError("Toteuta tämä funktio!")

    def save_feature_set(
        self,
        df: pd.DataFrame,
        name: str,
        version: str = "1.0",
        entity_column: str = "business_id",
        ttl_hours: int = 24,
    ) -> FeatureMetadata:
        """
        Tallenna feature-setti offline-storeen (Parquet) ja online-cacheen.

        Args:
            df: Feature DataFrame
            name: Feature-setin nimi
            version: Versio
            entity_column: Entity key (esim. business_id)
            ttl_hours: Time to live tunteina

        TODO:
            1. Validoi: entity_column löytyy df:stä
            2. Tallenna Parquet: store_dir / f"{name}_v{version}.parquet"
            3. Tallenna metadata: store_dir / f"{name}_v{version}_meta.json"
            4. Päivitä online cache: self._online_cache[name] = df.set_index(entity_column).to_dict('index')
            5. Palauta FeatureMetadata
        """
        raise NotImplementedError("Toteuta tämä funktio!")

    def load_feature_set(self, name: str, version: str = "1.0") -> pd.DataFrame:
        """
        Lataa offline feature-setti Parquetista.

        TODO:
            1. path = store_dir / f"{name}_v{version}.parquet"
            2. Tarkista: path.exists()
            3. Tarkista: is_fresh(name, version) — onko data vanhentunut?
            4. pd.read_parquet(path)
        """
        raise NotImplementedError("Toteuta tämä funktio!")

    def get_online_features(
        self,
        entity_id: str,
        feature_set_name: str,
        features: list[str] = None,
    ) -> dict:
        """
        Hae yhden entityn featuret online-cachesta (nopea, API:a varten).

        Args:
            entity_id: Esim. business_id "0112038-9"
            feature_set_name: Mistä feature-setistä haetaan
            features: Mitkä featuret haetaan (None = kaikki)

        Returns:
            dict: {"company_age_years": 30, "industry_size": 150, ...}

        TODO:
            1. Tarkista: feature_set_name löytyy online cachesta
            2. Tarkista: entity_id löytyy
            3. Jos features annettu: palauta vain ne
            4. Muuten: palauta kaikki
            5. Jos ei löydy: raise FeatureNotFoundError tai palauta None

        Tämä on kriittinen polku API:ssa — sen pitää olla NOPEA (<1ms).
        Dict-haku on O(1), Parquet-luku on O(n).
        """
        raise NotImplementedError("Toteuta tämä funktio!")

    def is_fresh(self, name: str, version: str = "1.0") -> bool:
        """
        Tarkista onko feature-setti vielä tuore (TTL ei ylitetty).

        TODO:
            1. Lue metadata: created_at ja ttl_hours
            2. Jos datetime.now() - created_at > timedelta(hours=ttl_hours):
               return False (vanhentunut!)
            3. Muuten: return True
        """
        raise NotImplementedError("Toteuta tämä funktio!")

    def list_feature_sets(self) -> list[FeatureMetadata]:
        """
        Listaa kaikki tallennetut feature-setit ja niiden metadata.

        TODO:
            1. Glob: store_dir / "*_meta.json"
            2. Lue jokainen -> palauta lista FeatureMetadata-olioita
        """
        raise NotImplementedError("Toteuta tämä funktio!")


# --- Käyttöesimerkki (API:ssa) ---
#
# store = SimpleFeatureStore()
#
# # Offline: tallenna batchina lasketut featuret
# features_df = build_feature_matrix(...)
# store.save_feature_set(features_df, "company_features", entity_column="business_id")
#
# # Online: hae yhden yrityksen featuret API-pyynnössä
# features = store.get_online_features("0112038-9", "company_features")
# prediction = model.predict(pd.DataFrame([features]))


def main():
    """
    TODO:
        1. Luo SimpleFeatureStore
        2. Generoi synteettinen feature-data
        3. Tallenna: store.save_feature_set(df, "test_features")
        4. Hae online: store.get_online_features("0112038-9", "test_features")
        5. Tulosta: feature-setin metadata
    """
    raise NotImplementedError("Toteuta tämä funktio!")


if __name__ == "__main__":
    main()
