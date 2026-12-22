# ER diagram databáze Dino Run (SQLite 3)

Následující ER diagram odpovídá skriptu [schema.sql](../schema.sql). Vizuální verze v png je uložena v [ER_diagram.png](ER_diagram.png).

![ER diagram databáze Dino Run](ER_diagram.png)

```mermaid
erDiagram
    USER ||--o| NASTAVENI : "má (1:1)"
    USER ||--o{ HRA : "odehraje (1:N)"
    HRA ||--o{ HRA_TAG : "je označena (1:N)"
    TAG ||--o{ HRA_TAG : "patří k (1:N)"

    USER {
        INTEGER id PK "AUTOINCREMENT"
        TEXT jmeno UK "NOT NULL"
        TEXT heslo "NOT NULL (hash)"
    }

    NASTAVENI {
        INTEGER id PK, FK "→ user.id (CASCADE)"
        TEXT key_binds "NOT NULL, DEFAULT 'SPACE'"
    }

    HRA {
        INTEGER id PK "AUTOINCREMENT"
        INTEGER user_id FK "NOT NULL → user.id (CASCADE)"
        INTEGER score "NOT NULL, DEFAULT 0"
        INTEGER cas "NOT NULL, DEFAULT 0"
        TEXT vytvoreno "NOT NULL, DEFAULT CURRENT_TIMESTAMP"
    }

    TAG {
        INTEGER id PK "AUTOINCREMENT"
        TEXT nazev UK "NOT NULL"
    }

    HRA_TAG {
        INTEGER hra_id PK, FK "→ hra.id (CASCADE)"
        INTEGER tag_id PK, FK "→ tag.id (CASCADE)"
    }
```

## Vztahy mezi tabulkami
- **1:1 (`user` ↔ `nastaveni`)** — každý uživatel má nejvýše jeden řádek nastavení; `nastaveni.id` je sdílený primární i cizí klíč.
- **1:N (`user` → `hra`)** — jeden hráč může odehrát libovolný počet her, každá hra patří právě jednomu hráči.
- **M:N (`hra` ↔ `tag` přes `hra_tag`)** — jedna hra může mít více štítků (např. `Hardcore`, `Speedrun`) a jeden štítek může být přiřazen více hrám.

## Kontrola normalizace (BCNF)
Všechny tabulky splňují **Boyceho-Coddovu normální formu (BCNF)**, protože každý determinant každé netriviální funkční závislosti je nadklíčem:
- `user`: kandidátní klíče `{id}`, `{jmeno}` → určují `heslo`.
- `nastaveni`: kandidátní klíč `{id}` → určuje `key_binds`.
- `hra`: kandidátní klíč `{id}` → určuje `user_id`, `score`, `cas`, `vytvoreno`.
- `tag`: kandidátní klíče `{id}`, `{nazev}` → žádné další atributy.
- `hra_tag`: kandidátní klíč `{hra_id, tag_id}` → vazební tabulka složená pouze z klíče.
