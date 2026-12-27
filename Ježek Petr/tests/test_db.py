
import sqlite3
import pytest
from pathlib import Path

from src.db import (
    pripoj_db,
    vytvor_uzivatele,
    najdi_uzivatele,
    uloz_vysledek,
    nacti_vysledky
)


@pytest.fixture
def testovaci_db(tmp_path):
    """Pripravi samostatnou docasnou databazi pro testovani."""
    cesta = tmp_path / "testovaci.db"

    spojeni = sqlite3.connect(cesta)
    spojeni.execute("PRAGMA foreign_keys = ON")

    schema_cesta = Path(__file__).resolve().parent.parent / "databaze" / "schema.sql"
    schema = schema_cesta.read_text(encoding="utf-8")

    spojeni.executescript(schema)
    spojeni.close()

    return cesta


def test_pripojeni_k_databazi(testovaci_db):
    """Overi pripojeni k testovaci databazi."""
    spojeni = pripoj_db(testovaci_db)

    assert spojeni is not None

    spojeni.close()


def test_vytvoreni_uzivatele(testovaci_db):
    """Overi vytvoreni noveho uzivatele."""
    vysledek = vytvor_uzivatele(
        "testovaci_hrac", "test_hash", testovaci_db
    )

    assert vysledek is True

    uzivatel = najdi_uzivatele("testovaci_hrac", testovaci_db)

    assert uzivatel is not None
    assert uzivatel["jmeno"] == "testovaci_hrac"


def test_nalezeni_uzivatele(testovaci_db):
    """Overi vyhledani existujiciho uzivatele."""
    vytvor_uzivatele("testovaci_hrac", "test_hash", testovaci_db)

    uzivatel = najdi_uzivatele("testovaci_hrac", testovaci_db)

    assert uzivatel is not None
    assert uzivatel["jmeno"] == "testovaci_hrac"


def test_odmitnuti_duplicity_uzivatele(testovaci_db):
    """Overi, ze nelze vytvorit dva uzivatele se stejnym jmenem."""
    prvni = vytvor_uzivatele(
        "testovaci_hrac", "test_hash", testovaci_db
    )
    druhy = vytvor_uzivatele(
        "testovaci_hrac", "jiny_hash", testovaci_db
    )

    assert prvni is True
    assert druhy is False


def test_ulozeni_vysledku_hry(testovaci_db):
    """Overi ulozeni vysledku hry do databaze."""
    vytvor_uzivatele("testovaci_hrac", "test_hash", testovaci_db)

    uzivatel = najdi_uzivatele("testovaci_hrac", testovaci_db)

    vysledek = uloz_vysledek(
        uzivatel["id"], 150, 60, testovaci_db
    )

    assert vysledek is True

    spojeni = pripoj_db(testovaci_db)
    hra = spojeni.execute(
        "SELECT score, cas FROM hra WHERE user_id = ?",
        (uzivatel["id"],)
    ).fetchone()
    spojeni.close()

    assert hra is not None
    assert hra["score"] == 150
    assert hra["cas"] == 60


def test_nacteni_vysledku_hry(testovaci_db):
    """Overi nacteni vysledku konkretniho uzivatele."""
    vytvor_uzivatele("testovaci_hrac", "test_hash", testovaci_db)

    uzivatel = najdi_uzivatele("testovaci_hrac", testovaci_db)

    uloz_vysledek(uzivatel["id"], 200, 80, testovaci_db)
    uloz_vysledek(uzivatel["id"], 150, 60, testovaci_db)

    vysledky = nacti_vysledky(uzivatel["id"], testovaci_db)

    assert len(vysledky) == 2
    assert vysledky[0]["score"] == 200
    assert vysledky[1]["score"] == 150
