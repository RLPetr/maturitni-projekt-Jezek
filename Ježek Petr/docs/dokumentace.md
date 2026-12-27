# Technická dokumentace – Dino Run

## 1. Účel projektu

Dino Run je školní maturitní projekt propojující počítačovou hru, webovou aplikaci a relační databázi.

Hráč ovládá dinosaura, přeskakuje překážky a snaží se dosáhnout co nejvyššího skóre. Během hry se postupně zvyšuje její obtížnost.

Databáze uchovává uživatelské účty a výsledky jednotlivých her. Webová aplikace slouží k představení hry, registraci a přihlášení uživatelů a zobrazení herních výsledků.

Cílem projektu je vytvořit funkční aplikaci a ukázat propojení několika různých programovacích technologií.

## 2. Použité technologie

| Technologie | Verze | Využití |
|---|---|---|
| Python | 3.10.11 | Programování herní části |
| Pygame | 2.6.1 | Herní okno, grafika a ovládání |
| SQLite | 3.40.1 v Pythonu | Relační databáze |
| SQL | – | Práce s databází |
| HTML5 | – | Struktura webových stránek |
| CSS3 | – | Vzhled webových stránek |
| PHP | 8.6.1 | Serverová část webu |
| bcrypt | 5.1.0 | Ověřování a hashování hesel v Pythonu |
| pytest | 9.2.0 | Automatizované testování |
| Git | – | Správa verzí projektu |
| Draw.io | – | Tvorba diagramů |
| Visual Studio Code | – | Vývojové prostředí |

## 3. Struktura projektu

Projekt je rozdělen do několika složek podle jejich účelu.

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

### 3.1 Herní část – game/

- `hra.py` – hlavní řízení hry, herní smyčka, počítání skóre a ukládání výsledků.
- `menu.py` – vykreslování hlavního menu a obrazovky Game Over.
- `hrac.py` – pohyb hráče, skákání, animace a kolizní obdélník.
- `kaktusy.py` – vytváření překážek, jejich pohyb a kontrola kolizí.
- `zem.py` – modul pro vykreslování pohyblivé země, který není v aktuální verzi aktivně využíván.
- `nastaveni.py` – společné konstanty, rozměry okna a nastavení herních objektů.
- `prihlaseni.py` – přihlašovací obrazovka a ověření uživatele.
- `images/` – grafické soubory hry.

### 3.2 Databázová část – databaze/

- `schema.sql` – definice databázových tabulek, klíčů a omezení.
- `data.sql` – vzorové databázové záznamy.
- `dotazy.sql` – ukázkové SQL dotazy.
- `dino_run.db` – databázový soubor SQLite.
- `diagram/ER_diagram.png` – grafické znázornění struktury databáze.

### 3.3 Webová část – web/

- `index.html` – hlavní stránka obsahující informace o hře, pravidla, obrázky, vývojové diagramy a informace o autorovi.
- `login.html` – přihlašovací formulář.
- `register.html` – registrační formulář.
- `vysledky.html` – HTML šablona výsledkové tabulky.
- `login.php` – zpracování přihlášení uživatele.
- `register.php` – zpracování registrace nového uživatele.
- `vysledky.php` – načítání a zobrazování výsledků z databáze.
- `logout.php` – odhlášení uživatele.
- `db.php` – připojení webové aplikace k databázi.
- `style.css` – společný vzhled webových stránek.
- `images/` – obrázky hry a vývojové diagramy.

### 3.4 Vstupní a pomocné soubory

- `src/main.py` – vstupní bod herní aplikace.
- `src/db.py` – funkce pro komunikaci herní části s databází.
- `tests/test_db.py` – automatizované databázové testy.
- `tests/overeni_dotazu.py` – pomocný skript pro ruční ověřování SQL dotazů.
- `requirements.txt` – seznam potřebných Python knihoven.
- `.gitignore` – seznam souborů a složek, které nemají být ukládány do Git repozitáře.

## 4. Fungování hry

Po spuštění aplikace se zobrazí přihlašovací obrazovka. Uživatel zadá své uživatelské jméno a heslo, které jsou ověřeny pomocí databáze.

Po úspěšném přihlášení se zobrazí hlavní menu. Hráč spustí hru stisknutím mezerníku.

Během hry se překážky pohybují směrem k dinosaurovi. Hráč je přeskakuje pomocí mezerníku. Herní smyčka zajišťuje aktualizaci objektů, vykreslování grafiky, kontrolu kolizí a počítání skóre.

S rostoucím skóre se zvyšuje rychlost překážek, a tím také obtížnost hry.

Při kolizi s překážkou se hra ukončí, výsledek se uloží do databáze a zobrazí se obrazovka Game Over. Hráč může zahájit nové kolo stisknutím klávesy R.

### 4.1 Ovládání

| Ovládací prvek | Funkce |
|---|---|
| Mezerník | Spuštění hry |
| Mezerník během hry | Skok dinosaura |
| R | Restart po skončení hry |
| Zavření okna | Ukončení aplikace |

### 4.2 Technické parametry hry

- Rozlišení herního okna: 900 × 400 pixelů.
- Maximální snímková frekvence: 60 FPS.
- Počáteční rychlost překážek: 5 pixelů za snímek.
- Animace dinosaura využívá dva obrázky.
- Překážky jsou vybírány ze dvou grafických variant.
- Kolize jsou kontrolovány pomocí obdélníků Pygame.

## 5. Webová aplikace

Webová aplikace obsahuje čtyři základní HTML stránky, které jsou propojeny společnou navigací a využívají jednotný CSS soubor.

Serverová část je vytvořena pomocí PHP. Pro komunikaci s databází SQLite využívá rozhraní PDO.

Registrace umožňuje vytvoření nového uživatelského účtu. Při registraci se kontroluje vyplnění údajů, shoda hesel, délka hesla a dostupnost uživatelského jména.

Hesla jsou ukládána ve formě bcrypt hashů, nikoliv jako původní text.

Přihlášení uživatele na webu využívá PHP sessions. Přihlášený uživatel může zobrazit výsledkovou tabulku a následně se odhlásit.

Výsledková tabulka načítá údaje přímo z databáze a řadí je sestupně podle dosaženého skóre.

## 6. Databáze

Projekt využívá relační databázi SQLite. Databázový soubor je umístěn v `databaze/dino_run.db`.

### 6.1 Databázové tabulky

| Tabulka | Účel |
|---|---|
| `user` | Uživatelské účty |
| `nastaveni` | Nastavení ovládání uživatelů |
| `hra` | Výsledky jednotlivých her |
| `tag` | Štítky přiřaditelné ke hrám |
| `hra_tag` | Propojovací tabulka mezi hrami a štítky |

### 6.2 Databázové vazby

- **1:N** – jeden uživatel může mít více záznamů odehraných her.
- **1:1** – jeden uživatel může mít nejvýše jeden záznam nastavení.
- **M:N** – jedna hra může mít více štítků a jeden štítek může být přiřazen více hrám.

Vazba M:N je realizována pomocí propojovací tabulky `hra_tag`.

Databáze využívá primární a cizí klíče, omezení UNIQUE, NOT NULL a CHECK. U vybraných cizích klíčů je použito ON DELETE CASCADE.

### 6.3 Normalizace databáze

Databáze je navržena s ohledem na Boyce-Coddovu normální formu (BCNF).

Jednotlivé tabulky obsahují údaje vztahující se ke konkrétní entitě. Uživatelské údaje nejsou opakovaně ukládány do tabulky her, ale jsou propojeny pomocí identifikátoru uživatele.

V tabulkách `user`, `nastaveni`, `hra` a `tag` jsou jednotlivé záznamy identifikovány primárními klíči. Uživatelské jméno, název štítku a identifikátor uživatele v tabulce nastavení mají omezení jedinečnosti.

Propojovací tabulka `hra_tag` využívá složený primární klíč.

Při předpokládaných funkčních závislostech návrh odpovídá BCNF, protože determinanty netriviálních funkčních závislostí jsou nadklíče.

### 6.4 SQL dotazy

Soubor `dotazy.sql` obsahuje příklady následujících SQL operací:

- SELECT – výběr dat.
- WHERE – filtrování záznamů.
- ORDER BY – řazení výsledků.
- JOIN – spojování tabulek.
- GROUP BY – seskupování záznamů.
- LIKE – vyhledávání podle části textu.
- UPDATE – úprava existujících záznamů.
- DELETE – odstranění záznamů.

Pro bezpečnější komunikaci s databází využívá herní i webová část parametrizované SQL dotazy.

### 6.5 ER diagram

ER diagram databáze je uložen v souboru:

`databaze/diagram/ER_diagram.png`

Diagram znázorňuje jednotlivé tabulky, jejich atributy, klíče a vzájemné vazby.

## 7. Propojení jednotlivých částí projektu

Herní a webová část využívají společnou databázi SQLite.

Herní část komunikuje s databází pomocí Python knihovny sqlite3. Webová část využívá PHP a rozhraní PDO.

Datový tok projektu:

1. Uživatel si vytvoří účet prostřednictvím webové aplikace.
2. Uživatelské jméno a hash hesla jsou uloženy do databáze.
3. Uživatel se pomocí stejného účtu přihlásí do hry.
4. Hráč odehraje herní kolo.
5. Při ukončení kola kolizí se uloží identifikátor hráče, skóre a čas hry.
6. Webová aplikace načte uložené výsledky.
7. Výsledky se zobrazí ve výsledkové tabulce.

Díky společné databázi není nutné přenášet výsledky mezi hrou a webem ručně.

## 8. Vývojové diagramy

Projekt obsahuje tři vývojové diagramy vytvořené v aplikaci Draw.io.

| Diagram | Popis |
|---|---|
| `prihlaseni_diagram.png` | Průběh přihlášení a ověřování uživatele |
| `herni_smycka_diagram.png` | Průběh hry, ovládání, kolize a restart |
| `ukladani_vysledku_diagram.png` | Ukládání herních výsledků do databáze |

Diagramy jsou uloženy ve složce `web/static/images/` a jsou zobrazeny na hlavní webové stránce.

## 9. Instalace a spuštění

### 9.1 Požadavky na prostředí

- Nainstalovaný Python 3.
- Nainstalované PHP s podporou SQLite.
- Potřebné Python knihovny.
- Webový prohlížeč.
- Přístup k souborům projektu.

### 9.2 Instalace závislostí

Po stažení repozitáře je nutné otevřít hlavní složku projektu a nainstalovat potřebné knihovny pomocí příkazu:

```bash
python -m pip install -r requirements.txt
```

Soubor `requirements.txt` obsahuje:

```text
pygame==2.6.1
pytest==9.2.0
bcrypt==5.1.0
```

### 9.3 Spuštění hry

Z hlavní složky projektu se hra spustí příkazem:

```bash
python -m src.main
```

Po spuštění se zobrazí přihlašovací obrazovka.

Pro vytvoření nového účtu je možné využít registraci na webové stránce.

### 9.4 Spuštění webu

Pro spuštění webové aplikace je nutné mít nainstalované PHP a povolená rozšíření pdo_sqlite a sqlite3.

Pokud je PHP dostupné v systémové proměnné PATH, lze server spustit příkazem:

```bash
php -S 127.0.0.1:8000 -t web
```

Pokud PHP není dostupné v PATH, je nutné použít úplnou cestu k souboru php.exe.

Na vývojovém počítači byl v terminálu Git Bash použit příkaz:

```bash
/c/php/php-8.6.1-nts-Win32-vs18-x64/php.exe -S 127.0.0.1:8000 -t web
```

Po spuštění serveru se webová aplikace otevře v prohlížeči na adrese:

http://127.0.0.1:8000/templates/index.html

Terminál s běžícím PHP serverem musí zůstat otevřený.

### 9.5 Inicializace databáze

Databázový soubor `dino_run.db` je součástí projektu, proto není při běžném spuštění nutné vytvářet novou databázi.

Pro vytvoření databázových tabulek je připravena funkce `inicializuj_db()` v souboru `src/db.py`, která načítá soubor `schema.sql`.

Funkci lze spustit příkazem:

```bash
python -c "from src.db import inicializuj_db; inicializuj_db()"
```

Pro naplnění nové databáze vzorovými záznamy je připraven soubor `data.sql`, který lze spustit pomocí nástroje pro správu SQLite databází.

Vzorové uživatelské záznamy obsahují zástupné hodnoty hesel. Pro vytvoření účtu použitelného k přihlášení je nutné využít registraci nebo vytvořit platný bcrypt hash.

## 10. Testování

Pro automatizované testování je využívána knihovna pytest.

Automatizované testy ověřují základní funkce databázové vrstvy. Pracují s dočasnou databází, aby nedocházelo k úpravám skutečných herních výsledků.

### 10.1 Automatizované testy

| Test | Ověřovaná funkce | Výsledek |
|---|---|---|
| test_pripojeni_k_databazi | Připojení k databázi | Úspěšný |
| test_vytvoreni_uzivatele | Vytvoření uživatele | Úspěšný |
| test_nalezeni_uzivatele | Vyhledání uživatele | Úspěšný |
| test_odmitnuti_duplicity_uzivatele | Odmítnutí duplicitního účtu | Úspěšný |
| test_ulozeni_vysledku_hry | Uložení výsledku hry | Úspěšný |
| test_nacteni_vysledku_hry | Načtení výsledků hry | Úspěšný |

Testy se spouštějí příkazem:

```bash
python -m pytest -v
```

Poslední ověření proběhlo dne 27. 12. 2026.

Výsledek:

```text
6 passed in 0.15s
```

Všechny automatizované testy proběhly úspěšně bez chyb a upozornění.

### 10.2 Ruční testování

Během vývoje byly ručně ověřovány následující funkce:

- Spuštění hry.
- Přihlášení uživatele do hry.
- Ovládání dinosaura.
- Pohyb překážek a kontrola kolizí.
- Restart hry.
- Ukládání herních výsledků.
- Registrace uživatele na webu.
- Přihlášení a odhlášení na webu.
- Zobrazení výsledků z databáze.
- Použití stejného účtu ve hře i na webu.

Pro ruční ověřování SQL dotazů je připraven soubor `tests/overeni_dotazu.py`.

```bash
python tests/overeni_dotazu.py
```

Tento skript vytváří kopii databáze, na které jsou ověřovány operace GROUP BY, LIKE, UPDATE a DELETE.

## 11. Omezení a známé nedostatky

- Hra obsahuje jeden základní herní režim.
- Hra využívá statické pozadí.
- Modul pro pohyblivou zem není v aktuální verzi využíván.
- Databázová tabulka nastavení není zatím aktivně propojena s ovládáním hry.
- Systém štítků je připraven v databázi, ale není aktivně využíván v herním ani webovém rozhraní.
- Vzorové uživatelské účty nemají platné hashe hesel.
- Webová aplikace je určena především pro lokální provoz a školní prezentaci.
- Automatizované testy se zaměřují na databázovou vrstvu, nikoliv na všechny funkce hry a webu.
- Kompatibilitu se školními počítači v učebně VT6 je nutné ověřit.

## 12. Správa verzí

Projekt je spravován pomocí systému Git a ukládán do vzdáleného repozitáře na GitHubu.

Jednotlivé změny jsou zaznamenávány pomocí commitů s popisnými zprávami.

Příklady commit zpráv:

```text
feat: pridani ukladani herniho skore
fix: oprava kolize s prekazkou
docs: doplneni uzivatelskeho manualu
update: uprava vzhledu webu
```

Soubor `.gitignore` zajišťuje, aby se do repozitáře nepřidávaly nepotřebné dočasné soubory, mezipaměť Pythonu, testovací databáze a další pomocné soubory.

## 13. Autor a informace o projektu

- Název projektu: Dino Run
- Autor: Petr Ježek
- Školní rok: 2026/2027
- Typ projektu: Maturitní projekt
- Verze dokumentace: 1.0
- Datum aktualizace: 27. 12. 2026