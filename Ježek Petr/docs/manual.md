# Uživatelský manuál -- Dino Run

> **Stav dokumentu:** pracovní verze. Doplňte údaje označené hranatými
> závorkami až po dokončení a otestování hry a webové části. Manuál
> nesmí popisovat jako hotové funkce, které ještě nejsou implementované.

## 1. O projektu

Dino Run je projekt, jehož hlavní částí je jednoduchá běžecká hra
vytvořená v jazyce Python s knihovnou Pygame. Hráč ovládá dinosaura,
vyhýbá se překážkám a snaží se dosáhnout co nejvyššího skóre.

Projekt dále obsahuje databázi SQLite pro ukládání uživatelů, nastavení,
herních výsledků a tagů. Součástí projektu je také webová prezentace,
která má poskytovat informace o hře a zobrazovat herní výsledky.

**Poznámka:** Konkrétní funkce přihlášení, registrace, ukládání výsledků
a webového zobrazení popisujte jako dostupné až poté, co budou skutečně
dokončené a otestované.

## 2. Požadavky

-   Počítač s operačním systémem \[doplňte ověřený operační systém\].
-   Nainstalovaný Python \[doplňte ověřenou verzi\].
-   Nainstalovaná knihovna Pygame.
-   Databáze SQLite.
-   Pro webovou část \[doplňte požadovaný způsob spuštění a serverové
    prostředí, pokud je použito\].

## 3. Instalace a spuštění

1.  Stáhněte nebo naklonujte projekt z gitového úložiště.

2.  Otevřete složku projektu ve vývojovém prostředí nebo terminálu.

3.  Nainstalujte závislosti uvedené v souboru `requirements.txt`:

    ``` bash
    pip install -r requirements.txt
    ```

4.  \[Doplňte přesný příkaz pro vytvoření nebo inicializaci databáze.\]

5.  Spusťte hru příkazem:

    ``` bash
    [DOPLŇTE OVĚŘENÝ PŘÍKAZ PRO SPUŠTĚNÍ HRY]
    ```

6.  Webovou část spusťte podle jejího skutečného řešení:

    \[DOPLŇTE PŘESNÝ POSTUP A ADRESU WEBU.\]

> Před odevzdáním ověřte celý postup na školním počítači v učebně VT6.

## 4. Popis uživatelského rozhraní hry

### 4.1 Hlavní menu

Po spuštění se zobrazí hlavní menu hry.

-   **Start:** \[doplňte skutečný způsob zahájení hry\].
-   **Ukončení:** \[doplňte skutečný způsob ukončení hry\].

### 4.2 Průběh hry

Hráč ovládá dinosaura a vyhýbá se kaktusům. Cílem je vydržet co nejdéle
a získat co nejvyšší skóre.

-   **Ovládání:** \[doplňte skutečné klávesy nebo ovládací prvky\].
-   **Skóre:** \[popište, jak se skóre skutečně počítá\].
-   **Konec hry:** \[popište, co se stane při kolizi\].

### 4.3 Obrazovka po skončení hry

Po skončení hry se zobrazí \[doplňte skutečný obsah obrazovky\]. Hráč
může \[doplňte, zda a jak lze hru restartovat nebo ukončit\].

## 5. Příklady použití

1.  Spusťte aplikaci podle kapitoly 3.
2.  V hlavním menu zvolte spuštění hry.
3.  Pomocí ovládacích prvků se vyhýbejte překážkám.
4.  Po skončení hry si prohlédněte dosažené skóre.
5.  \[Doplňte skutečný postup uložení výsledku a zobrazení výsledků na
    webu.\]

## 6. Webová část

Webová část projektu obsahuje informace o hře, její pravidla a \[doplňte
skutečný seznam stránek\]. Navigace umožňuje přecházet mezi jednotlivými
stránkami.

Pokud jsou dokončeny, popište zde také:

-   registraci nového uživatele,
-   přihlášení a odhlášení,
-   zobrazení herních výsledků,
-   případné filtrování nebo řazení výsledků.

**Postup registrace a přihlášení:** \[doplňte až podle hotového webu.\]

**Zobrazení výsledků:** \[doplňte přesný postup a údaje, které web
zobrazuje.\]

## 7. Databáze a ukládání výsledků

Projekt používá databázi SQLite. Databázové tabulky podle návrhu ER
diagramu:

-   `user` -- uživatelské účty,
-   `nastaveni` -- nastavení ovládání uživatele,
-   `hra` -- záznamy jednotlivých her,
-   `tag` -- štítky,
-   `hra_tag` -- propojení her a štítků.

Způsob ukládání a načítání výsledků: \[doplňte po dokončení propojení
hry a databáze.\]

## 8. Chybové stavy a řešení problémů

  -----------------------------------------------------------------------
  Problém                             Možná příčina a řešení
  ----------------------------------- -----------------------------------
  Hra se nespustí                     Ověřte instalaci Pythonu, Pygame a
                                      závislostí. Zkontrolujte, zda
                                      spouštíte projekt ze správné
                                      složky.

  Chybí obrázek nebo jiný soubor      Ověřte, zda jsou soubory ve
                                      správných složkách a zda jejich
                                      názvy odpovídají cestám v programu.

  Nelze se připojit k databázi        Ověřte cestu k databázovému souboru
                                      a správné vytvoření tabulek.

  Webová stránka se nezobrazí         Ověřte spuštění webového serveru a
                                      použitou adresu.

  Výsledek se neuloží                 Ověřte spojení s databází a
                                      případné chybové hlášení aplikace.
  -----------------------------------------------------------------------

Tato tabulka uvádí obecné postupy. Před finálním odevzdáním ji upravte
podle skutečných chybových hlášení a ověřeného chování programu.

## 9. Omezení

-   \[Doplňte známá omezení hry.\]
-   \[Doplňte omezení webové části.\]
-   \[Doplňte případná omezení databáze nebo podporovaných systémů.\]

## 10. Autor a verze

-   **Autor:** \[doplňte jméno\]
-   **Název projektu:** Dino Run
-   **Verze:** \[doplňte verzi\]
-   **Datum poslední aktualizace:** \[doplňte datum\]
