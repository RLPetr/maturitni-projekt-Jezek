# Uživatelský manuál k aplikaci

## Postup spuštění
1. Otevřete složku `Ježek Petr` v terminálu.
2. Nainstalujte závislosti příkazem `pip install -r requirements.txt`.
3. **Desktopová hra:** spusťte `python -B src/main.py`.
4. **Webové rozhraní:** spusťte `python -B web/app.py` a otevřete v prohlížeči adresu `http://127.0.0.1:5000`.

> Parametr `-B` (nebo `PYTHONDONTWRITEBYTECODE=1`) brání vytváření složek `__pycache__` a souborů `.pyc`. Při prvním spuštění hry nebo webu se automaticky vytvoří databáze `databaze/dino_run.db` ze skriptů `schema.sql` a `data.sql`.

## Popis uživatelského rozhraní (Hra)
- **Hlavní menu:**
  - Pole **Hráč** – klikněte do pole, napište svou přezdívku (výchozí `petr`) a potvrďte klávesou `ENTER` nebo kliknutím mimo pole. Hra si z databáze načte vaši uloženou klávesu pro skok.
  - **START** – spustí novou hru.
  - **OPTIONS** – otevře nastavení klávesy skoku a štítku hry.
  - **EXIT** (nebo `ESC` v menu) – ukončí aplikaci.
- **Options:**
  - **ZMĚNIT KLÁVESU** – cyklicky přepíná `SPACE`, `UP ARROW` a `W`. Změna se uloží do tabulky `nastaveni`, pokud hráč existuje v databázi.
  - **ZMĚNIT ŠTÍTEK** – vybírá štítek (`Casual`, `Speedrun`, `Hardcore`), který se přiřadí k další odehrané hře.
- **Hra:**
  - Zelený dinosaurus běží automaticky, zvolenou klávesou přeskakujete kaktusy.
  - Vpravo nahoře vidíte aktuální skóre, čas v sekundách a vybraný štítek; vlevo nahoře jméno hráče a klávesu skoku.
  - Klávesou `ESC` se vrátíte do hlavního menu.
- **Game Over:**
  - Po kolizi zobrazí finální skóre, čas běhu a informaci, zda se výsledek uložil do databáze.
  - Rychlý restart provedete tlačítkem **HRÁT ZNOVU**, klávesou `R` nebo skokovou klávesou.

## Příklady použití webu
1. **Registrace a přihlášení (`/login`):** zadejte jméno a heslo (min. 4 znaky) a klikněte na *Registrovat nový účet*, případně *Přihlásit se*.
2. **Žebříčky a statistiky (`/stats`):** zobrazuje TOP 10 výsledků z databáze, souhrn podle hráčů a seznam štítků. Výsledky můžete filtrovat podle části jména hráče a podle štítku.
3. **Ovládací panel (`/gameplay`):** po přihlášení umožňuje uložit klávesu skoku (projeví se i ve hře) a přiřazovat štítky k vlastním odehraným hrám.

## Chybové stavy
- **Hráč není v databázi:** pokud ve hře zadáte nezaregistrovanou přezdívku, hra normálně běží, ale na konci skóre neuloží a zobrazí upozornění. Registrujte se na webu.
- **Duplicitní uživatelské jméno / krátké heslo:** web zobrazí červené upozornění a účet nevytvoří.
- **Demo účty z `data.sql`:** mají pouze zástupné hashe, proto se na ně přes web nelze přihlásit – pro přihlášení založte nový účet.
