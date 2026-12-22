-- Schéma databáze Dino Run (SQLite 3)
-- Soubor lze spustit opakovaně při inicializaci prázdné databáze dino_run.db.

-- V SQLite je nutné zapnout kontrolu cizích klíčů pro každé připojení.
PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------------
-- Tabulka user: registrovaní hráči (1:1 s nastaveni, 1:N s hra)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,          -- primární klíč hráče
    jmeno TEXT NOT NULL UNIQUE                     -- unikátní přezdívka hráče
        CHECK (length(trim(jmeno)) > 0),
    heslo TEXT NOT NULL                            -- hash hesla (nikdy plaintext)
        CHECK (length(heslo) > 0)
);

-- ---------------------------------------------------------------------------
-- Tabulka nastaveni: herní předvolby konkrétního hráče (1:1 s user)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS nastaveni (
    id INTEGER PRIMARY KEY,                        -- sdílený PK a zároveň FK na user.id
    key_binds TEXT NOT NULL DEFAULT 'SPACE'        -- výchozí klávesa pro skok
        CHECK (key_binds IN ('SPACE', 'UP_ARROW', 'W')),
    FOREIGN KEY (id) REFERENCES user(id) ON DELETE CASCADE
);

-- ---------------------------------------------------------------------------
-- Tabulka hra: záznamy odehraných her a skóre (1:N z user)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS hra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,          -- primární klíč odehrané hry
    user_id INTEGER NOT NULL,                      -- vlastník záznamu (FK -> user.id)
    score INTEGER NOT NULL DEFAULT 0               -- dosažené skóre (nezáporné)
        CHECK (score >= 0),
    cas INTEGER NOT NULL DEFAULT 0                 -- doba běhu v sekundách (nezáporná)
        CHECK (cas >= 0),
    vytvoreno TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, -- datum a čas uložení hry
    FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE
);

-- ---------------------------------------------------------------------------
-- Tabulka tag: číselník štítků pro kategorizaci her (např. Hardcore, Speedrun)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS tag (
    id INTEGER PRIMARY KEY AUTOINCREMENT,          -- primární klíč štítku
    nazev TEXT NOT NULL UNIQUE                     -- unikátní název štítku
        CHECK (length(trim(nazev)) > 0)
);

-- ---------------------------------------------------------------------------
-- Vazební tabulka hra_tag: vztah M:N mezi tabulkami hra a tag
-- Každá hra může mít více štítků a jeden štítek může patřit více hrám.
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS hra_tag (
    hra_id INTEGER NOT NULL,                       -- FK na hra.id
    tag_id INTEGER NOT NULL,                       -- FK na tag.id
    PRIMARY KEY (hra_id, tag_id),                  -- složený PK zabrání duplicitě vazby
    FOREIGN KEY (hra_id) REFERENCES hra(id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id) REFERENCES tag(id) ON DELETE CASCADE
);

-- Indexy pro rychlejší filtrování a spojování tabulek
CREATE INDEX IF NOT EXISTS idx_hra_user_id ON hra(user_id);
CREATE INDEX IF NOT EXISTS idx_hra_score ON hra(score DESC);
CREATE INDEX IF NOT EXISTS idx_hra_tag_tag_id ON hra_tag(tag_id);
