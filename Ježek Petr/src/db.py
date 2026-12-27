
import sqlite3
from pathlib import Path


DB_CESTA = Path(__file__).resolve().parent.parent / "databaze" / "dino_run.db"
SCHEMA_CESTA = DB_CESTA.parent / "schema.sql"


def pripoj_db(cesta=DB_CESTA):
    """Vytvori pripojeni k SQLite databazi."""
    spojeni = sqlite3.connect(cesta)
    spojeni.row_factory = sqlite3.Row
    spojeni.execute("PRAGMA foreign_keys = ON")
    return spojeni


def inicializuj_db():
    """Vytvori tabulky podle SQL schema souboru."""
    if not SCHEMA_CESTA.exists():
        raise FileNotFoundError("Soubor schema.sql nebyl nalezen.")

    sql = SCHEMA_CESTA.read_text(encoding="utf-8")
    spojeni = pripoj_db()

    try:
        spojeni.executescript(sql)
    finally:
        spojeni.close()


def vytvor_uzivatele(jmeno, heslo_hash, cesta=DB_CESTA):
    """Vytvori noveho uzivatele v databazi."""
    spojeni = pripoj_db(cesta)

    try:
        spojeni.execute(
            'INSERT INTO "user" (jmeno, heslo) VALUES (?, ?)',
            (jmeno, heslo_hash)
        )
        spojeni.commit()
        return True

    except sqlite3.IntegrityError as chyba:
        print("Chyba SQLite:", chyba)
        return False

    finally:
        spojeni.close()


def najdi_uzivatele(jmeno, cesta=DB_CESTA):
    """Vyhleda uzivatele podle jmena."""
    spojeni = pripoj_db(cesta)

    try:
        uzivatel = spojeni.execute(
            'SELECT * FROM "user" WHERE jmeno = ?',
            (jmeno,)
        ).fetchone()

        return uzivatel

    finally:
        spojeni.close()


def uloz_vysledek(user_id, score, cas, cesta=DB_CESTA):
    """Ulozi vysledek hry do databaze."""
    spojeni = pripoj_db(cesta)

    try:
        spojeni.execute(
            """
            INSERT INTO hra (user_id, score, cas)
            VALUES (?, ?, ?)
            """,
            (user_id, score, cas)
        )
        spojeni.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        spojeni.close()


def nacti_vysledky(user_id, cesta=DB_CESTA):
    """Nacte vsechny vysledky konkretniho uzivatele."""
    spojeni = pripoj_db(cesta)

    try:
        vysledky = spojeni.execute(
            """
            SELECT id, score, cas, vytvoreno
            FROM hra
            WHERE user_id = ?
            ORDER BY score DESC
            """,
            (user_id,)
        ).fetchall()

        return vysledky

    finally:
        spojeni.close()
