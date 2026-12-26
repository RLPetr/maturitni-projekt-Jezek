# Technická dokumentace -- Dino Run

> **Pracovní verze:** Tento dokument popisuje navrženou strukturu
> projektu. Údaje označené `[DOPLNIT]` doplň podle skutečného stavu a po
> otestování. Neuváděj jako hotové funkce, které ještě nejsou
> implementované.

## 1. Účel projektu

Dino Run je školní projekt propojující hru, webovou prezentaci a
databázi. Hráč ovládá dinosaura, vyhýbá se překážkám a snaží se
dosáhnout co nejvyššího skóre. Databáze má uchovávat uživatele,
nastavení ovládání a výsledky her. Webová část má představovat hru a
zobrazovat herní výsledky.

## 2. Použité technologie

  Technologie   Využití
  ------------- ---------------------------------------
  Python 3      Programovací jazyk herní části
  Pygame        Herní okno, vykreslování a vstupy
  SQLite        Relační databáze
  SQL           Vytváření tabulek a práce s daty
  HTML5         Struktura webových stránek
  CSS3          Vzhled webových stránek
  \[DOPLNIT\]   Serverová část webu, pokud je použita
  Git           Správa verzí

Použité verze: Python `[DOPLNIT]`, Pygame `[DOPLNIT]`, SQLite
`[DOPLNIT]`.

## 3. Struktura projektu

Předpokládaná struktura:

``` text
Dino Run/
├── databaze/
│   ├── schema.sql
│   ├── data.sql
│   ├── dotazy.sql
│   └── diagram/
│       └── ER_diagram.png
├── docs/
│   ├── manual.md
│   ├── dokumentace.md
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
│   └── images/
├── src/
│   ├── main.py
│   └── db.py
├── tests/
├── web/
└── requirements.txt
```

> Strukturu uprav podle skutečných souborů v repozitáři. Položky, které
> ještě neexistují, nejsou hotovou součástí projektu.

### 3.1 Herní část -- `game/`

-   `hra.py` -- hlavní řízení hry a herní smyčka.
-   `menu.py` -- vykreslení hlavního menu a obrazovky po skončení hry.
-   `hrac.py` -- hráč, skákání a animace.
-   `kaktusy.py` -- překážky, jejich pohyb a kontrola kolizí.
-   `zem.py` -- vykreslení a posouvání země.
-   `nastaveni.py` -- společné konstanty a nastavení hry.
-   `images/` -- grafické soubory hry.

### 3.2 Databázová část -- `databaze/`

-   `schema.sql` -- vytvoření tabulek a jejich omezení.
-   `data.sql` -- vzorová data.
-   `dotazy.sql` -- ukázkové SQL dotazy.
-   `diagram/ER_diagram.png` -- ER diagram databáze.

### 3.3 Webová část -- `web/`

Web bude obsahovat HTML stránky, společný CSS soubor a případné
serverové skripty pro komunikaci s databází. Konkrétní soubory a jejich
funkce: `[DOPLNIT podle skutečné struktury webu]`.

### 3.4 Vstupní a pomocné soubory

-   `src/main.py` -- plánovaný vstupní bod aplikace.
-   `src/db.py` -- plánované funkce pro komunikaci hry s databází.
-   `tests/` -- automatizované testy.
-   `requirements.txt` -- seznam Python závislostí.

## 4. Databáze

Projekt používá relační databázi SQLite. Návrh databáze je uložen v
`databaze/diagram/ER_diagram.png`.

  Tabulka       Účel
  ------------- -----------------------------------
  `user`        Uživatelské účty
  `nastaveni`   Nastavení ovládání uživatele
  `hra`         Záznamy jednotlivých her
  `tag`         Štítky přiřaditelné ke hrám
  `hra_tag`     Propojovací tabulka pro vztah M:N

Vazby: - Jeden uživatel může mít více záznamů her (1:N). - Jeden
uživatel může mít nejvýše jedno nastavení ovládání (1:1). - Jedna hra
může mít více tagů a jeden tag může být přiřazen více hrám (M:N přes
`hra_tag`).

Databázové skripty: - `schema.sql` -- definice tabulek, primárních a
cizích klíčů a omezení. - `data.sql` -- testovací záznamy. -
`dotazy.sql` -- výběr, filtrování, řazení, spojování a úprava dat.

Umístění databázového souboru: `[DOPLNIT]`.

Postup vytvoření databáze a spuštění SQL skriptů: `[DOPLNIT a ověřit]`.

Způsob připojení hry a webu k databázi: `[DOPLNIT po implementaci]`.

## 5. Datové toky a komunikace částí

Zamýšlený tok dat:

1.  Hráč spustí hru a odehraje herní kolo.
2.  Hra získá skóre a další údaje o odehrané hře.
3.  Herní část předá údaje databázové vrstvě.
4.  Databáze uloží záznam hry přiřazený uživateli.
5.  Webová část načte uložené výsledky a zobrazí je.

Tento popis vyjadřuje plánované fungování. Po dokončení propojení jej
uprav podle skutečné implementace.

## 6. Instalace a spuštění

### 6.1 Příprava prostředí

1.  Naklonuj nebo stáhni repozitář.
2.  Otevři hlavní složku projektu.
3.  Ověř instalaci Pythonu.
4.  Nainstaluj závislosti:

``` bash
pip install -r requirements.txt
```

### 6.2 Spuštění hry

Přesný příkaz pro spuštění: `[DOPLNIT a ověřit]`.

### 6.3 Spuštění webu

Použitý server a přesný postup spuštění: `[DOPLNIT a ověřit]`.

### 6.4 Inicializace databáze

Přesný postup vytvoření databázového souboru a spuštění SQL skriptů:
`[DOPLNIT a ověřit]`.

## 7. Závislosti

Python balíčky jsou uvedeny v `requirements.txt`. Jejich aktuální obsah
a verze: `[DOPLNIT podle souboru]`.

Další požadavky na prostředí, například webový server nebo databázový
nástroj: `[DOPLNIT]`.

## 8. Testování

Projekt má obsahovat alespoň dva automatizované testy důležitých funkcí.

  Test     Ověřovaná funkce   Stav
  -------- ------------------ -----------------------
  Test 1   \[DOPLNIT\]        \[NEHOTOVO / HOTOVO\]
  Test 2   \[DOPLNIT\]        \[NEHOTOVO / HOTOVO\]

Příkaz pro spuštění testů: `[DOPLNIT]`.

Výsledek posledního ověření: `[DOPLNIT datum a výsledek]`.

## 9. Omezení a známé nedostatky

-   \[DOPLNIT známá omezení herní části.\]
-   \[DOPLNIT známá omezení webové části.\]
-   \[DOPLNIT známá omezení databáze.\]
-   Kompatibilitu se školními počítači v učebně VT6 je nutné ověřit.

## 10. Správa verzí

Projekt je spravován pomocí systému Git. Změny ukládej pravidelnými a
výstižnými commit zprávami.

Příklady:

``` text
feat: pridani ukladani herniho skore
fix: oprava kolize s prekazkou
docs: doplneni uzivatelskeho manualu
```

## 11. Autor a informace o projektu

-   Název: Dino Run
-   Autor: `[DOPLNIT]`
-   Školní rok: `[DOPLNIT]`
-   Verze dokumentace: 0.1
-   Datum aktualizace: `[DOPLNIT]`
