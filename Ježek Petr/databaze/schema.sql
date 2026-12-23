-- Dino Run: vytvoreni struktury databaze
-- Databaze: SQLite

PRAGMA foreign_keys = ON;

-- Uzivatele
CREATE TABLE IF NOT EXISTS "user" (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    jmeno TEXT NOT NULL UNIQUE,
    heslo TEXT NOT NULL
);

-- Nastaveni ovladani: jeden uzivatel muze mit nejvyse jedno nastaveni
CREATE TABLE IF NOT EXISTS nastaveni (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL UNIQUE,
    key_binds TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES "user"(id)
        ON DELETE CASCADE
);

-- Jednotlive zaznamy her uzivatele
CREATE TABLE IF NOT EXISTS hra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    score INTEGER NOT NULL DEFAULT 0 CHECK (score >= 0),
    cas INTEGER NOT NULL DEFAULT 0 CHECK (cas >= 0),
    vytvoreno TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES "user"(id)
        ON DELETE CASCADE
);

-- Kategorie / stitky, ktere lze priradit hram
CREATE TABLE IF NOT EXISTS tag (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nazev TEXT NOT NULL UNIQUE
);

-- Propojovaci tabulka pro vazbu M:N mezi hrou a tagem
CREATE TABLE IF NOT EXISTS hra_tag (
    tag_id INTEGER NOT NULL,
    hra_id INTEGER NOT NULL,
    PRIMARY KEY (tag_id, hra_id),
    FOREIGN KEY (tag_id) REFERENCES tag(id)
        ON DELETE CASCADE,
    FOREIGN KEY (hra_id) REFERENCES hra(id)
        ON DELETE CASCADE
);
