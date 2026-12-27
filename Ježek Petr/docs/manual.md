# Uživatelský manuál – Dino Run

## 1. O projektu

Dino Run je jednoduchá počítačová hra vytvořená v programovacím jazyce Python s využitím knihovny Pygame.

Hráč ovládá dinosaura, přeskakuje překážky a snaží se dosáhnout co nejvyššího skóre. Obtížnost hry se postupně zvyšuje.

Součástí projektu je také webová aplikace, která umožňuje registraci, přihlášení, zobrazení herních výsledků a získání informací o hře.

Herní a webová část využívají společnou databázi SQLite.

## 2. Požadavky

Pro správné fungování projektu je potřeba:

- Počítač s operačním systémem Windows.
- Python 3, ověřená verze 3.10.11.
- Pygame 2.6.1.
- bcrypt 5.1.0.
- PHP s podporou SQLite, ověřená verze 8.6.1.
- Webový prohlížeč.
- Kompletní složka projektu.

Potřebné Python knihovny jsou uvedeny v souboru `requirements.txt`.

## 3. Instalace a spuštění

### 3.1 Příprava projektu

1. Stáhněte nebo naklonujte projekt z GitHubu.
2. Otevřete hlavní složku projektu.
3. Otevřete terminál.
4. Nainstalujte potřebné knihovny příkazem:

```bash
python -m pip install -r requirements.txt
```

Databázový soubor je součástí projektu, proto není při běžném spuštění nutné vytvářet novou databázi.

### 3.2 Spuštění webové aplikace

V hlavní složce projektu spusťte PHP server příkazem:

```bash
php -S 127.0.0.1:8000 -t web
```

Pokud není PHP dostupné v systémové proměnné PATH, použijte úplnou cestu k souboru php.exe podle jeho umístění v počítači.

Následně otevřete webový prohlížeč a zadejte adresu:

http://127.0.0.1:8000/templates/index.html

Terminál s běžícím serverem nezavírejte, dokud webovou aplikaci používáte.

### 3.3 Vytvoření uživatelského účtu

Před prvním spuštěním hry si vytvořte uživatelský účet.

1. Otevřete webovou aplikaci.
2. V navigaci vyberte registraci.
3. Zadejte uživatelské jméno.
4. Zadejte heslo.
5. Zopakujte heslo pro jeho potvrzení.
6. Potvrďte registraci.

Uživatelské jméno nesmí být již obsazené. Hesla se musí shodovat a jejich délka musí odpovídat povolenému rozsahu 6 až 72 bajtů.

Po úspěšné registraci budete přesměrováni na přihlašovací stránku.

### 3.4 Spuštění hry

Otevřete nový terminál v hlavní složce projektu a zadejte příkaz:

```bash
python -m src.main
```

Po spuštění se zobrazí herní okno s přihlašovacím formulářem.

Zadejte stejné uživatelské jméno a heslo, které jste použili při registraci na webu.

Po úspěšném přihlášení se zobrazí hlavní menu hry.

## 4. Uživatelské rozhraní hry

### 4.1 Přihlašovací obrazovka

Přihlašovací obrazovka obsahuje pole pro uživatelské jméno, pole pro heslo a přihlašovací tlačítko.

Zadávané heslo je skryto pomocí hvězdiček.

Pokud jsou přihlašovací údaje nesprávné, zobrazí se chybové hlášení a uživatel může údaje zadat znovu.

![Přihlašovací obrazovka](../web/static/images/menu.png)

### 4.2 Hlavní menu

Po úspěšném přihlášení se zobrazí hlavní menu s názvem hry a pokynem ke spuštění.

Hra se spustí stisknutím mezerníku.

### 4.3 Průběh hry

Hráč ovládá dinosaura, který se vyhýbá přibližujícím se kaktusům.

Stisknutím mezerníku dinosaurus vyskočí. Cílem je vyhýbat se překážkám co nejdéle.

V levé horní části herního okna se zobrazuje aktuální skóre. Skóre se postupně zvyšuje během hraní.

S rostoucím skóre se zvyšuje rychlost překážek a obtížnost hry.

![Průběh hry](../web/static/images/hra.png)

### 4.4 Obrazovka Game Over

Při kolizi dinosaura s překážkou herní kolo končí.

Zobrazí se obrazovka Game Over s dosaženým skóre a pokynem k restartování hry.

Výsledek dokončeného kola se automaticky ukládá do databáze.

Stisknutím klávesy R lze zahájit nové herní kolo.

![Game Over](../web/static/images/game_over.png)

## 5. Ovládání hry

| Klávesa nebo ovládací prvek | Funkce |
|---|---|
| Myš | Výběr přihlašovacích polí a tlačítka |
| Tab | Přepínání mezi přihlašovacími poli |
| Backspace | Mazání zadaného textu |
| Mezerník v hlavním menu | Spuštění hry |
| Mezerník během hry | Skok dinosaura |
| R | Restart po skončení hry |
| Křížek v rohu okna | Ukončení aplikace |

## 6. Webová aplikace

Webová aplikace obsahuje čtyři základní stránky propojené společnou navigací.

### 6.1 Hlavní stránka

Hlavní stránka obsahuje:

- Představení hry Dino Run.
- Informace o fungování hry.
- Pravidla a ovládání.
- Obrázky ze hry.
- Vývojové diagramy.
- Informace o autorovi projektu.

### 6.2 Registrace

Registrační stránka umožňuje vytvoření nového uživatelského účtu.

Při registraci jsou kontrolovány zadané údaje, dostupnost uživatelského jména, shoda hesel a jejich délka.

Vytvořený účet lze následně využít ve hře i na webu.

### 6.3 Přihlášení

Na přihlašovací stránce zadejte své uživatelské jméno a heslo.

Po úspěšném přihlášení budete přesměrováni na stránku s herními výsledky.

Na stránce se zobrazí informace o přihlášeném uživateli.

Pro odhlášení klikněte na odkaz Odhlásit se. Následně budete přesměrováni na hlavní stránku.

### 6.4 Výsledky hráčů

Výsledková stránka zobrazuje uložené výsledky jednotlivých hráčů.

Výsledková tabulka obsahuje:

- Pořadí hráče.
- Uživatelské jméno.
- Dosažené skóre.
- Čas odehrané hry v sekundách.
- Datum a čas uložení výsledku.

Výsledky jsou automaticky řazeny od nejvyššího skóre po nejnižší.

Po dokončení nového herního kola stačí obnovit výsledkovou stránku v prohlížeči.

Výsledky jsou dostupné také bez přihlášení na webu.

## 7. Ukládání herních výsledků

Herní výsledky jsou ukládány do společné databáze SQLite.

Při dokončení herního kola kolizí se automaticky uloží:

- Identifikátor přihlášeného uživatele.
- Dosažené skóre.
- Délka odehrané hry.
- Datum a čas vytvoření záznamu.

Uživatel nemusí výsledky ukládat ručně.

Při zavření herního okna před dokončením kola se aktuální výsledek neuloží.

## 8. Příklad použití projektu

1. Spusťte webovou aplikaci.
2. Vytvořte si uživatelský účet.
3. Spusťte hru v novém terminálu.
4. Přihlaste se pomocí vytvořeného účtu.
5. Stiskněte mezerník pro zahájení hry.
6. Přeskakujte překážky pomocí mezerníku.
7. Po skončení hry si prohlédněte dosažené skóre.
8. Otevřete nebo obnovte výsledkovou stránku na webu.
9. Vyhledejte svůj uložený výsledek.
10. Pro další herní kolo stiskněte klávesu R.

## 9. Chybové stavy a řešení problémů

| Problém | Možné řešení |
|---|---|
| Hra se nespustí | Zkontrolujte instalaci Pythonu, potřebných knihoven a správnou složku projektu. |
| Chybí knihovna Pygame nebo bcrypt | Spusťte příkaz `python -m pip install -r requirements.txt`. |
| Chybí obrázek hry | Zkontrolujte obsah složky `game/images/`. |
| Webová stránka se nezobrazí | Ověřte spuštění PHP serveru a správnost adresy. |
| Příkaz php není rozpoznán | Použijte úplnou cestu k souboru php.exe. |
| Web se nepřipojí k databázi | Zkontrolujte dostupnost databázového souboru a povolení rozšíření SQLite v PHP. |
| Uživatelské jméno je obsazené | Zvolte jiné uživatelské jméno. |
| Hesla se při registraci neshodují | Zadejte do obou polí stejné heslo. |
| Heslo má nesprávnou délku | Použijte heslo odpovídající povolenému rozsahu. |
| Přihlášení se nezdařilo | Zkontrolujte uživatelské jméno a heslo. Případně vytvořte nový účet. |
| Výsledek se nezobrazuje na webu | Dokončete herní kolo kolizí a obnovte výsledkovou stránku. |
| Nelze uložit výsledek | Zkontrolujte dostupnost databáze a případná chybová hlášení v terminálu. |

## 10. Omezení projektu

- Hra obsahuje jeden základní herní režim.
- Ovládání hry je pevně nastavené.
- Hra neobsahuje režim pro více hráčů.
- Webová aplikace je určena především pro lokální provoz.
- Vzorové databázové účty se zástupnými hodnotami hesel nelze použít k přihlášení.
- Projekt byl vyvíjen a testován v prostředí Windows.
- Kompatibilitu se školními počítači v učebně VT6 je nutné ověřit.

## 11. Autor a informace o projektu

- Název projektu: Dino Run
- Autor: Petr Ježek
- Školní rok: 2026/2027
- Typ projektu: Maturitní projekt
- Verze manuálu: 1.0
- Datum poslední aktualizace: 27. 12. 2026