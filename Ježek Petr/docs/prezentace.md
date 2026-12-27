# Prezentace projektu – Dino Run

## 1. Představení projektu

**Název projektu:** Dino Run  
**Autor:** Petr Ježek  
**Školní rok:** 2026/2027  
**Typ projektu:** Maturitní projekt

Dino Run je jednoduchá 2D počítačová hra inspirovaná známou běhací hrou s dinosaurem.

Hlavním cílem hráče je přeskakovat překážky, vydržet co nejdéle a dosáhnout co nejvyššího skóre.

Projekt kromě samotné hry obsahuje webovou aplikaci a relační databázi. Všechny tři části jsou vzájemně propojené.

![Dino Run](../web/static/images/hra.png)

## 2. Problém a jeho řešení

Cílem projektu bylo vytvořit vlastní počítačovou hru a zároveň si prakticky vyzkoušet propojení několika oblastí programování.

Samotná hra umožňuje získávat skóre, ale pro dlouhodobé uchovávání výsledků a jejich porovnávání je potřeba další řešení.

Proto byla vytvořena společná databáze, která uchovává uživatelské účty a výsledky jednotlivých her.

Webová aplikace umožňuje vytvoření účtu, přihlášení a zobrazení uložených výsledků.

## 3. Cílová skupina

Projekt je určen především pro hráče, kteří mají rádi jednoduché a rychlé arkádové hry.

Hra je vhodná pro uživatele, kteří si chtějí krátit volný čas, překonávat vlastní rekordy a porovnávat své výsledky s ostatními hráči.

Díky jednoduchému ovládání není nutné mít předchozí zkušenosti s podobnými hrami.

## 4. Hlavní funkce projektu

### Herní část

- Přihlášení uživatele.
- Hlavní menu hry.
- Ovládání a animace dinosaura.
- Pohyb překážek.
- Kontrola kolizí.
- Počítání dosaženého skóre.
- Postupné zvyšování obtížnosti.
- Obrazovka Game Over.
- Možnost restartování hry.
- Automatické ukládání výsledků.

### Webová část

- Představení hry a jejích pravidel.
- Registrace nových uživatelů.
- Přihlášení a odhlášení.
- Zobrazení výsledků hráčů.
- Řazení výsledků podle skóre.
- Zobrazení vývojových diagramů.

### Databázová část

- Ukládání uživatelských účtů.
- Ukládání hashovaných hesel.
- Ukládání herních výsledků.
- Propojení uživatelů s odehranými hrami.
- Zpracování SQL dotazů.
- Společná komunikace s herní a webovou částí.

## 5. Použité technologie

| Technologie | Využití |
|---|---|
| Python | Programování herní části |
| Pygame | Grafika, ovládání a herní logika |
| HTML5 | Struktura webových stránek |
| CSS3 | Vzhled webových stránek |
| PHP | Serverová část webové aplikace |
| SQLite | Ukládání dat |
| SQL | Práce s databází |
| bcrypt | Hashování a ověřování hesel |
| pytest | Automatizované testování |
| Git a GitHub | Správa verzí projektu |
| Draw.io | Tvorba diagramů |
| Visual Studio Code | Vývojové prostředí |

## 6. Propojení jednotlivých částí

Hra vytvořená v Pythonu a webová aplikace vytvořená pomocí HTML, CSS a PHP využívají společnou databázi SQLite.

Uživatel se nejprve zaregistruje prostřednictvím webové aplikace. Následně se může pomocí stejného účtu přihlásit do hry.

Po dokončení herního kola je výsledek uložen do databáze a následně jej lze zobrazit na webové stránce.

Tím vzniká jeden propojený systém.

## 7. Přínos projektu

Při tvorbě projektu jsem si prakticky vyzkoušel několik oblastí vývoje softwaru:

- Programování hry v Pythonu.
- Práci s grafickými prvky a herní logikou.
- Tvorbu webových stránek pomocí HTML a CSS.
- Zpracování formulářů pomocí PHP.
- Návrh relační databáze.
- Vytváření SQL dotazů.
- Propojení jednotlivých částí aplikace.
- Automatizované testování.
- Správu verzí pomocí Gitu.
- Tvorbu technické dokumentace.

Výsledkem je funkční projekt, který propojuje herní, webovou a databázovou část.

## 8. Ukázka projektu

### 8.1 Přihlášení do hry

Uživatel se přihlásí pomocí účtu vytvořeného na webové stránce.

![Přihlášení do hry](../web/static/images/menu.png)

### 8.2 Průběh hry

Hráč ovládá dinosaura pomocí mezerníku, přeskakuje překážky a získává skóre.

![Průběh hry](../web/static/images/hra.png)

### 8.3 Konec hry

Při kolizi s překážkou se zobrazí obrazovka Game Over a výsledek se uloží do databáze.

![Game Over](../web/static/images/game_over.png)

### 8.4 Praktická ukázka při obhajobě

1. Představení hlavní webové stránky.
2. Registrace nového uživatele.
3. Přihlášení do hry.
4. Odehrání herního kola.
5. Zobrazení uloženého výsledku na webu.
6. Představení databáze a jejího ER diagramu.
7. Ukázka automatizovaných testů.

## 9. Testování projektu

Projekt obsahuje šest automatizovaných testů, které ověřují základní funkce databázové vrstvy.

Všechny testy proběhly úspěšně bez chyb a upozornění.

Během vývoje bylo také ručně ověřováno fungování hry, registrace, přihlášení, ukládání výsledků a komunikace mezi hrou a webem.

## 10. Možnosti dalšího rozvoje

Projekt by bylo možné v budoucnu rozšířit o:

- Další druhy překážek.
- Zvukové efekty a hudbu.
- Více herních režimů.
- Vlastní nastavení ovládání.
- Pohyblivé pozadí.
- Uživatelské profily.
- Herní statistiky.
- Systém úspěchů.
- Využití databázových štítků.
- Zveřejnění webové aplikace na internetu.

Tyto funkce představují možnosti budoucího rozšíření a nejsou součástí aktuální verze.

## 11. Závěr

Cílem maturitního projektu bylo vytvořit vlastní počítačovou hru a propojit ji s webovou aplikací a relační databází.

Výsledkem je hra Dino Run, která umožňuje přihlášení uživatelů, hraní jednotlivých kol, ukládání výsledků a jejich následné zobrazení na webu.

Při tvorbě projektu jsem získal praktické zkušenosti s programováním, tvorbou webových stránek, databázemi, testováním a správou verzí.

Projekt zároveň poskytuje základ pro další rozvoj a přidávání nových funkcí.

**Děkuji za pozornost.**