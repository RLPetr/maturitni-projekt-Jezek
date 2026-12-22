-- Vzorová data (DML) pro databázi Dino Run (SQLite 3)
-- Obsahuje minimálně 3 záznamy v každé tabulce.
-- Spouštějte po vytvoření tabulek pomocí schema.sql.

PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------------
-- 1. Hráči (user)
-- Pozn.: Uvedené hodnoty ve sloupci heslo jsou pouze ukázkové zástupné hashe
-- pro testování. V ostré webové aplikaci je nutné generovat hashe přes
-- password_hash() v PHP (nebo odpovídající bcrypt/argon2 funkci v Pythonu).
-- ---------------------------------------------------------------------------
INSERT OR IGNORE INTO user (id, jmeno, heslo) VALUES
    (1, 'dino_master', '$2y$10$demoHashDinoMasterReplaceInProduction00000000000000001'),
    (2, 'speedy',      '$2y$10$demoHashSpeedyReplaceInProduction000000000000000000002'),
    (3, 'tester',      '$2y$10$demoHashTesterReplaceInProduction000000000000000000003'),
    (4, 'petr',        '$2y$10$demoHashPetrReplaceInProduction00000000000000000000004');

-- ---------------------------------------------------------------------------
-- 2. Nastavení ovládání (nastaveni) – vztah 1:1 k user
-- ---------------------------------------------------------------------------
INSERT OR IGNORE INTO nastaveni (id, key_binds) VALUES
    (1, 'SPACE'),
    (2, 'UP_ARROW'),
    (3, 'W'),
    (4, 'SPACE');

-- ---------------------------------------------------------------------------
-- 3. Štítky (tag) – odpovídají ukázkám ve web/stats.html a web/gameplay.html
-- ---------------------------------------------------------------------------
INSERT OR IGNORE INTO tag (id, nazev) VALUES
    (1, 'Hardcore'),
    (2, 'Speedrun'),
    (3, 'Casual');

-- ---------------------------------------------------------------------------
-- 4. Odehrané hry (hra) – vztah 1:N z user
-- První tři hodnoty odpovídají ukázkám v web/stats.html.
-- ---------------------------------------------------------------------------
INSERT OR IGNORE INTO hra (id, user_id, score, cas, vytvoreno) VALUES
    (1, 1, 1250, 145, '2026-11-10 14:20:00'),
    (2, 2,  980, 112, '2026-11-11 16:05:00'),
    (3, 3,  450,  58, '2026-11-12 09:30:00'),
    (4, 1, 1100, 128, '2026-11-15 18:10:00'),
    (5, 4,  760,  89, '2026-11-20 11:45:00'),
    (6, 2, 1320, 150, '2026-11-25 20:00:00');

-- ---------------------------------------------------------------------------
-- 5. Přiřazení štítků ke hrám (hra_tag) – vztah M:N
-- Např. hra č. 1 má dva štítky (Hardcore i Speedrun), štítek Casual má více her.
-- ---------------------------------------------------------------------------
INSERT OR IGNORE INTO hra_tag (hra_id, tag_id) VALUES
    (1, 1), -- dino_master (1250): Hardcore
    (1, 2), -- dino_master (1250): Speedrun
    (2, 2), -- speedy (980): Speedrun
    (3, 3), -- tester (450): Casual
    (4, 1), -- dino_master (1100): Hardcore
    (5, 3), -- petr (760): Casual
    (6, 1), -- speedy (1320): Hardcore
    (6, 2); -- speedy (1320): Speedrun
