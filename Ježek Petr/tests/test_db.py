from src.db import pripoj_db, vytvor_uzivatele, najdi_uzivatele


def test_pripojeni_k_databazi():
    spojeni = pripoj_db()

    assert spojeni is not None

    spojeni.close()


def test_vytvoreni_uzivatele():
    vysledek = vytvor_uzivatele("testovaci_hrac", "test_hash")

    assert vysledek is True

    uzivatel = najdi_uzivatele("testovaci_hrac")

    assert uzivatel is not None
    assert uzivatel["jmeno"] == "testovaci_hrac"

def test_nalezeni_uzivatele():
    uzivatel = najdi_uzivatele("testovaci_hrac")

    assert uzivatel is not None
    assert uzivatel["jmeno"] == "testovaci_hrac"