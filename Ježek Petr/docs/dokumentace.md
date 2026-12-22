# Technická dokumentace projektu

## Účel projektu
Účelem tohoto maturitního projektu je vytvoření hry **Dino Run** propojené přes sdílenou relační databázi **SQLite 3** s webovou aplikací pro registraci hráčů, nastavení ovládání a zobrazování výsledků.

## Použité technologie
- **Hra:** Python 3.x, Pygame 2.x
- **Web:** Python 3.x, Flask 3.x, HTML5, CSS3 (bez CSS frameworků)
- **Databáze:** SQLite 3 (sdílený soubor `databaze/dino_run.db`, bez nutnosti běžícího DB serveru ve VT6)
- **Verzování:** Git

## Struktura projektu
- `/databaze` – SQL skripty (`schema.sql`, `data.sql`, `dotazy.sql`) a podsložka `diagram/` (`ER_diagram.png`, `er_diagram.md`).
- `/docs` – uživatelská a technická dokumentace.
- `/src` – sdílená databázová vrstva (`db.py`) a zdrojový kód hry (`main.py`).
- `/game/assets/images` – herní obrázky (`dino 1.png`, `dino 2.png`, `kaktus 1.png`, `kaktus 2.png`, `pozadi.png`).
- `/web` – Flask aplikace (`app.py`), šablony (`templates/*.html`) a styl (`static/style.css`).
- `requirements.txt` – seznam Python závislostí (`pygame`, `flask`).

## Spuštění a závislosti
1. Nainstalujte závislosti: `pip install -r requirements.txt`
2. Spusťte hru: `python -B src/main.py`
3. Spusťte webovou aplikaci: `python -B web/app.py` a otevřete `http://127.0.0.1:5000`

## Omezení
- Lokální SQLite soubor je určen pro single-PC demonstraci (např. ve školní učebně VT6); při současném zápisu více instancí se spoléhá na výchozí zamykání SQLite.
- Ukázkové záznamy v `data.sql` obsahují zástupné hashe hesel, které nelze použít pro přihlášení na webu (je nutné se zaregistrovat).
