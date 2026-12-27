# Přehled projektu – Dino Run

## 1. Základní informace

**Název projektu:** Dino Run  
**Autor:** Petr Ježek  
**Školní rok:** 2026/2027  
**Verze projektu:** 1.0  
**Typ projektu:** Maturitní projekt

Dino Run je jednoduchá 2D počítačová hra vytvořená v programovacím jazyce Python s využitím knihovny Pygame.

Součástí projektu je webová aplikace a relační databáze SQLite, které slouží k registraci uživatelů, přihlašování, ukládání herních výsledků a jejich následnému zobrazení.

Projekt je rozdělen do několika samostatných částí, aby byl zdrojový kód přehlednější a umožňoval další rozšiřování.

## 2. Struktura projektu

```text
Dino Run/
├── databaze/
│   ├── schema.sql
│   ├── data.sql
│   ├── dotazy.sql
│   ├── dino_run.db
│   └── diagram/
│       └── ER_diagram.png
├── docs/
│   ├── dokumentace.md
│   ├── manual.md
│   ├── prezentace.md
│   └── prehled.md
├── game/
│   ├── __init__.py
│   ├── hra.py
│   ├── menu.py
│   ├── hrac.py
│   ├── kaktusy.py
│   ├── zem.py
│   ├── nastaveni.py
│   ├── prihlaseni.py
│   └── images/
├── src/
│   ├── main.py
│   └── db.py
├── tests/
│   ├── test_db.py
│   ├── test_main.py
│   └── overeni_dotazu.py
├── web/
│   ├── static/
│   │   ├── style.css
│   │   └── images/
│   ├── templates/
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── vysledky.html
│   │   ├── login.php
│   │   ├── register.php
│   │   ├── vysledky.php
│   │   └── logout.php
│   └── db.php
├── .gitignore
└── requirements.txt
```

### Význam jednotlivých složek

| Složka | Účel |
|---|---|
| `databaze/` | Databáze, SQL skripty a ER diagram |
| `docs/` | Dokumentace projektu |
| `game/` | Herní logika a grafické soubory |
| `src/` | Spuštění hry a komunikace s databází |
| `tests/` | Automatizované testy a ověřování SQL dotazů |
| `web/` | Webová aplikace |
| `web/static/` | CSS, obrázky a vývojové diagramy |
| `web/templates/` | HTML stránky a PHP skripty |

## 3. Použité technologie

| Technologie | Verze | Využití |
|---|---|---|
| Python | 3.10.11 | Herní logika |
| Pygame | 2.6.1 | Grafika a ovládání hry |
| SQLite | 3.40.1 v Pythonu | Relační databáze |
| SQL | – | Databázové operace |
| HTML5 | – | Struktura webu |
| CSS3 | – | Vzhled webu |
| PHP | 8.6.1 | Serverová část webu |
| bcrypt | 5.1.0 | Práce s hashovanými hesly v Pythonu |
| pytest | 9.2.0 | Automatizované testování |
| Git | – | Správa verzí |
| Draw.io | – | Tvorba diagramů |
| Visual Studio Code | – | Vývojové prostředí |

## 4. Hlavní části zdrojového kódu

### 4.1 Herní část

| Soubor | Odpovědnost |
|---|---|
| `game/hra.py` | Hlavní herní smyčka, skóre, čas, kolize a ukládání výsledků |
| `game/menu.py` | Hlavní menu a obrazovka Game Over |
| `game/hrac.py` | Skákání, animace a pohyb dinosaura |
| `game/kaktusy.py` | Překážky, jejich pohyb a kontrola kolizí |
| `game/zem.py` | Modul pro pohyblivou zem, aktuálně nevyužívaný |
| `game/nastaveni.py` | Konstanty a společná nastavení hry |
| `game/prihlaseni.py` | Přihlašovací formulář a ověřování uživatele |
| `src/main.py` | Vstupní bod herní aplikace |

Hlavní funkce `spust_hru()` se nachází v souboru `game/hra.py`.

Herní smyčka pracuje se třemi základními stavy:

- `menu` – zobrazení hlavního menu.
- `hra` – aktivní průběh herního kola.
- `konec` – obrazovka Game Over.

Přechody mezi jednotlivými stavy jsou řízeny vstupy uživatele a kontrolou kolizí.

### 4.2 Databázová vrstva

Komunikace herní části s databází je realizována v souboru `src/db.py`.

| Funkce | Účel |
|---|---|
| `pripoj_db()` | Vytvoření připojení k databázi |
| `inicializuj_db()` | Vytvoření databázových tabulek |
| `vytvor_uzivatele()` | Vložení nového uživatele |
| `najdi_uzivatele()` | Vyhledání uživatele podle jména |
| `uloz_vysledek()` | Uložení výsledku herního kola |
| `nacti_vysledky()` | Načtení výsledků konkrétního uživatele |

Databázové funkce využívají knihovnu sqlite3, která je součástí standardní knihovny Pythonu.

### 4.3 Webová část

| Soubor | Odpovědnost |
|---|---|
| `index.html` | Hlavní stránka projektu |
| `login.html` | Přihlašovací formulář |
| `register.html` | Registrační formulář |
| `vysledky.html` | HTML šablona výsledkové tabulky |
| `login.php` | Ověření přihlašovacích údajů |
| `register.php` | Registrace uživatele |
| `vysledky.php` | Načtení a zobrazení výsledků |
| `logout.php` | Ukončení uživatelské relace |
| `db.php` | Připojení k databázi pomocí PDO |
| `style.css` | Společný vzhled webových stránek |

HTML soubory zajišťují strukturu webových stránek. PHP skripty zpracovávají formuláře a komunikují s databází.

Přihlášení uživatele na webu je řešeno pomocí PHP sessions.

## 5. Databáze

Databáze SQLite je uložena v souboru `databaze/dino_run.db`.

Obsahuje pět tabulek:

| Tabulka | Účel |
|---|---|
| `user` | Uživatelské účty |
| `nastaveni` | Nastavení ovládání uživatelů |
| `hra` | Výsledky jednotlivých her |
| `tag` | Štítky přiřaditelné ke hrám |
| `hra_tag` | Propojení her a štítků |

### 5.1 Vztahy mezi tabulkami

- `user` – `nastaveni`: vztah 1:1, uživatel může mít nejvýše jeden záznam nastavení.
- `user` – `hra`: vztah 1:N.
- `hra` – `tag`: vztah M:N prostřednictvím tabulky `hra_tag`.

Databáze využívá primární a cizí klíče, omezení jedinečnosti a další databázová omezení.

Návrh databáze při předpokládaných funkčních závislostech odpovídá normální formě BCNF.

### 5.2 Databázové soubory

- `schema.sql` – vytvoření databázových tabulek a jejich vazeb.
- `data.sql` – vložení vzorových záznamů.
- `dotazy.sql` – ukázkové SQL dotazy.
- `dino_run.db` – databázový soubor.
- `diagram/ER_diagram.png` – ER diagram databáze.

### 5.3 ER diagram

![ER diagram databáze](../databaze/diagram/ER_diagram.png)

## 6. Datové toky a propojení částí

Projekt se skládá ze tří vzájemně propojených částí: hry, webové aplikace a databáze.

Herní část využívá pro komunikaci s databází knihovnu sqlite3. Webová část využívá PHP a rozhraní PDO.

Obě části pracují se stejným databázovým souborem.

### 6.1 Registrace uživatele

1. Uživatel vyplní registrační formulář na webu.
2. PHP skript zkontroluje zadané údaje.
3. Heslo je převedeno na bcrypt hash.
4. Nový účet je uložen do databáze.
5. Uživatel je přesměrován na přihlašovací stránku.

### 6.2 Přihlášení do hry

1. Uživatel spustí herní aplikaci.
2. Zobrazí se přihlašovací formulář.
3. Program vyhledá uživatele v databázi.
4. Pomocí bcrypt ověří zadané heslo.
5. Po úspěšném přihlášení získá identifikátor uživatele.
6. Zobrazí se hlavní menu hry.

### 6.3 Ukládání výsledků

1. Hráč zahájí herní kolo.
2. Herní smyčka zaznamenává skóre a čas hry.
3. Při kolizi s překážkou herní kolo končí.
4. Funkce `uloz_vysledek()` přijme identifikátor uživatele, skóre a čas.
5. Výsledek je vložen do tabulky `hra`.

### 6.4 Zobrazení výsledků na webu

1. Uživatel otevře výsledkovou stránku.
2. PHP vytvoří připojení k databázi.
3. SQL dotaz spojí tabulky `user` a `hra`.
4. Výsledky jsou seřazeny sestupně podle skóre.
5. PHP vloží získané údaje do HTML šablony.
6. Výsledková tabulka se zobrazí uživateli.

Propojení bylo ověřeno vytvořením účtu na webu, přihlášením do hry, odehráním herního kola a následným zobrazením uloženého výsledku na webu.

## 7. Jak začít s vývojem

### 7.1 Příprava prostředí

1. Stáhnout nebo naklonovat Git repozitář.
2. Otevřít hlavní složku projektu ve Visual Studio Code.
3. Zkontrolovat instalaci Pythonu a PHP.
4. Nainstalovat potřebné Python knihovny:

```bash
python -m pip install -r requirements.txt
```

5. Ověřit dostupnost databázového souboru.
6. Zkontrolovat povolení rozšíření pdo_sqlite a sqlite3 v PHP.

### 7.2 Spuštění hry

```bash
python -m src.main
```

### 7.3 Spuštění webu

```bash
php -S 127.0.0.1:8000 -t web
```

Pokud PHP není dostupné v systémové proměnné PATH, je nutné použít úplnou cestu k souboru php.exe.

Adresa webové aplikace:

http://127.0.0.1:8000/templates/index.html

### 7.4 Inicializace databáze

Pokud je potřeba vytvořit databázové tabulky, lze využít následující příkaz:

```bash
python -c "from src.db import inicializuj_db; inicializuj_db()"
```

Při běžném spuštění není inicializace nutná, protože databázový soubor je součástí projektu.

### 7.5 Úpravy projektu

| Požadovaná změna | Umístění |
|---|---|
| Změna velikosti herního okna | `game/nastaveni.py` |
| Úprava skákání dinosaura | `game/hrac.py` |
| Úprava překážek | `game/kaktusy.py` |
| Úprava obtížnosti a skóre | `game/hra.py` |
| Úprava hlavního menu | `game/menu.py` |
| Změna vzhledu webu | `web/static/style.css` |
| Úprava webových stránek | `web/templates/` |
| Úprava databázových funkcí | `src/db.py` |
| Změna návrhu databáze | `databaze/schema.sql` |

Při změně struktury existující databáze je nutné upravit také samotný databázový soubor. Změna souboru `schema.sql` automaticky neupraví již vytvořené tabulky.

## 8. Testování

Projekt využívá automatizované testování pomocí knihovny pytest.

Testy jsou umístěny v souboru `tests/test_db.py`.

Ověřují následující funkce:

- Připojení k databázi.
- Vytvoření uživatele.
- Vyhledání uživatele.
- Odmítnutí duplicitního uživatele.
- Uložení herního výsledku.
- Načtení herních výsledků.

Příkaz pro spuštění testů:

```bash
python -m pytest -v
```

Výsledek posledního testování:

```text
6 passed in 0.15s
```

Automatizované testy pracují s dočasnou databází.

Pro ruční ověřování SQL dotazů je připraven pomocný skript:

```bash
python tests/overeni_dotazu.py
```

Tento skript pracuje s kopií databáze, aby nedocházelo k úpravám původních dat při testování operací UPDATE a DELETE.

## 9. Rizika a omezení

### 9.1 Možná rizika

| Riziko | Popis |
|---|---|
| Chybějící knihovny | Hra se nemusí správně spustit. |
| Chybějící PHP rozšíření | Web nemusí komunikovat s databází. |
| Nedostupná databáze | Nelze načítat uživatele ani ukládat výsledky. |
| Chybějící grafické soubory | Hra nemusí správně načíst grafiku. |
| Rozdílné vývojové prostředí | Na jiném počítači může být nutné upravit nastavení prostředí. |
| Souběžný zápis do databáze | Při více současných zápisech může dojít k dočasnému uzamčení databáze. |
| Nedostatečné testování | Neotestované části mohou obsahovat chyby. |

### 9.2 Známá omezení

- Hra obsahuje jeden základní herní režim.
- Ovládání hry je pevně nastavené.
- Hra využívá statické pozadí.
- Modul `zem.py` není v aktuální verzi aktivně využíván.
- Databázové nastavení ovládání a systém štítků nejsou propojeny s uživatelským rozhraním.
- Vzorové účty obsahují zástupné hodnoty hesel.
- Webová aplikace je určena především pro lokální provoz.
- Automatizované testy pokrývají především databázovou vrstvu.
- Některé neočekávané databázové chyby nejsou samostatně ošetřeny.
- Kompatibilitu se školními počítači v učebně VT6 je nutné ověřit.

## 10. Verzování projektu

Projekt je verzován pomocí systému Git a vzdáleného repozitáře na GitHubu.

Jednotlivé změny jsou zaznamenávány pomocí commitů.

Příklady commit zpráv:

```text
feat: pridani ukladani herniho skore
fix: oprava kolize s prekazkou
docs: dokonceni technicke dokumentace
update: uprava vzhledu webu
```

Pro zobrazení historie projektu lze využít příkaz:

```bash
git log --oneline
```

Pro kontrolu celkového počtu commitů v aktuální větvi:

```bash
git rev-list --count HEAD
```

Soubor `.gitignore` zabraňuje přidávání nepotřebných dočasných souborů, testovacích databází a mezipaměti Pythonu do repozitáře.

## 11. Související dokumenty

| Dokument | Účel |
|---|---|
| `dokumentace.md` | Podrobná technická dokumentace |
| `manual.md` | Uživatelský návod |
| `prezentace.md` | Představení projektu a jeho přínosu |
| `prehled.md` | Rychlý technický přehled pro vývojáře |

## 12. Závěr

Projekt Dino Run propojuje herní, webovou a databázovou část do jednoho funkčního celku.

Rozdělení zdrojového kódu do samostatných souborů umožňuje snadnější orientaci v projektu, úpravy jednotlivých funkcí a další rozšiřování aplikace.