# Přehled projektu Dino Run

## 1. Základní informace

**Název projektu:** Dino Run  
**Autor:** [DOPLŇTE]  
**Školní rok:** [DOPLŇTE]  
**Verze projektu:** [DOPLŇTE]

Dino Run je projekt zaměřený na vytvoření jednoduché 2D hry v jazyce Python s knihovnou Pygame. Součástí projektu je také webová prezentace a databáze, které slouží k ukládání a zobrazování údajů o uživatelích a jejich herních výsledcích.

## 2. Struktura projektu

Následující struktura je plánovaná. Před odevzdáním ji upravte podle skutečného obsahu projektu.

```text
Dino Run/
├── databaze/
│   ├── schema.sql
│   ├── data.sql
│   ├── dotazy.sql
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
│   └── images/
├── src/
│   └── main.py
├── tests/
└── requirements.txt
```

### Význam jednotlivých složek

- **databaze/** – obsahuje SQL soubory pro vytvoření databáze, vložení vzorových dat a připravené SQL dotazy.
- **docs/** – obsahuje dokumentaci, uživatelský návod, prezentaci a přehled projektu.
- **game/** – obsahuje jednotlivé části hry, například hráče, překážky, zem a menu.
- **src/** – obsahuje hlavní spouštěcí soubor projektu.
- **tests/** – obsahuje automatizované testy.
- **requirements.txt** – seznam potřebných Python knihoven.

## 3. Použité technologie

| Technologie | Využití |
|---|---|
| Python 3 | Programovací jazyk herní části |
| Pygame | Grafika, ovládání a herní smyčka |
| HTML5 | Struktura webových stránek |
| CSS3 | Vzhled webových stránek |
| PHP nebo jiný jazyk probíraný ve výuce | Serverová část webu |
| SQL / SQLite | Ukládání a načítání dat |
| Git | Verzování projektu |
| pytest nebo unittest | Automatizované testování |

*Poznámka: Tabulku upravte podle technologií, které skutečně používáte.*

## 4. Databáze

Databáze je navržena pro ukládání uživatelů, jejich nastavení a herních výsledků. Obsahuje pět tabulek:

| Tabulka | Účel |
|---|---|
| `user` | Ukládá uživatelské účty. |
| `nastaveni` | Ukládá nastavení ovládání uživatele. |
| `hra` | Ukládá výsledky jednotlivých her. |
| `tag` | Obsahuje štítky nebo kategorie her. |
| `hra_tag` | Propojuje hry a štítky. |

### Vztahy mezi tabulkami

- `user` – `nastaveni`: vztah 1:1.
- `user` – `hra`: vztah 1:N.
- `hra` – `tag`: vztah M:N pomocí spojovací tabulky `hra_tag`.

### Databázové soubory

- `schema.sql` – vytváří tabulky a jejich vazby.
- `data.sql` – obsahuje vzorová data.
- `dotazy.sql` – obsahuje ukázkové SQL dotazy.
- `diagram/ER_diagram.png` – graficky znázorňuje strukturu databáze.

## 5. Datové toky a propojení částí

Projekt se skládá ze tří hlavních částí: hry, webu a databáze.

### Herní část

1. Uživatel spustí hru.
2. Hra zobrazí hlavní menu.
3. Uživatel zahájí hraní.
4. Během hry se zaznamenává skóre a délka hry.
5. Po skončení hry se výsledek uloží do databáze a přiřadí k uživateli.

**Stav ukládání výsledků:** [DOPLŇTE]

### Webová část

1. Uživatel otevře webovou prezentaci.
2. Web zobrazí informace o hře a její pravidla.
3. Uživatel se může zaregistrovat nebo přihlásit, pokud je tato funkce implementována.
4. Web může zobrazovat herní výsledky načtené z databáze.

**Stav webu a propojení s databází:** [DOPLŇTE]

### Databáze

Databáze uchovává údaje, se kterými pracuje hra nebo web. Konkrétní způsob komunikace musí odpovídat skutečné implementaci.

**Propojené části projektu:** [DOPLŇTE, které části spolu komunikují a jak jste to ověřili.]

## 6. Hlavní části kódu

| Soubor | Odpovědnost |
|---|---|
| `hra.py` | Řízení průběhu hry a hlavní herní smyčka |
| `menu.py` | Hlavní menu a obrazovka po skončení hry |
| `hrac.py` | Pohyb hráče a skákání |
| `kaktusy.py` | Překážky a jejich pohyb |
| `zem.py` | Zobrazení a pohyb země |
| `nastaveni.py` | Společné hodnoty a nastavení hry |
| `main.py` | Spuštění programu |
| `db.py` | Komunikace s databází, pokud je tento soubor používán |

## 7. Jak začít s vývojem

1. Otevřít hlavní složku projektu ve vývojovém prostředí.
2. Zkontrolovat instalaci Pythonu 3.
3. Nainstalovat knihovny uvedené v `requirements.txt`.
4. Připravit databázi podle `databaze/schema.sql`.
5. Spustit projekt příkazem: `[DOPLŇTE SKUTEČNÝ PŘÍKAZ]`.
6. Při vývoji upravovat příslušnou část projektu.
7. Průběžně ověřovat funkčnost a ukládat změny do Gitu.

Podrobnější postup spuštění je uveden v souboru `manual.md`.

## 8. Testování

Projekt má obsahovat alespoň dva automatizované testy. Ty slouží k ověření vybraných částí programu a pomáhají odhalovat chyby.

- **Testovací nástroj:** [DOPLŇTE]
- **Umístění testů:** `tests/`
- **Příkaz pro spuštění:** [DOPLŇTE]
- **Co testy ověřují:** [DOPLŇTE]

## 9. Rizika a omezení

Při vývoji je potřeba počítat s několika možnými problémy:

- **Chyba připojení k databázi:** hra nebo web nemusí být schopné načíst či uložit data.
- **Chyba při přihlašování:** je nutné správně ověřovat uživatele a bezpečně ukládat hesla.
- **Chyba v herní smyčce:** může způsobit zamrznutí nebo neočekávané ukončení hry.
- **Rozdílné prostředí:** projekt může vyžadovat konkrétní verzi Pythonu nebo knihoven.
- **Nedostatečné testování:** neotestované části mohou obsahovat chyby.

**Známá omezení projektu:** [DOPLŇTE podle skutečného stavu.]

## 10. Verzování projektu

Projekt je verzován pomocí systému Git. Změny se ukládají do commitů s popisnými zprávami, aby bylo možné sledovat postup vývoje.

- **Vzdálený repozitář:** [DOPLŇTE]
- **Počet commitů:** [DOPLŇTE]
- **Příklad commit zprávy:** `Pridani zakladniho menu hry`

Je potřeba dodržet požadovaný počet commitů v jednotlivých fázích projektu podle školního zadání.

## 11. Související dokumenty

- `dokumentace.md` – technická dokumentace projektu.
- `manual.md` – návod pro uživatele.
- `prezentace.md` – představení projektu, jeho cíle a přínosu.
- `prehled.md` – rychlý technický přehled projektu.
