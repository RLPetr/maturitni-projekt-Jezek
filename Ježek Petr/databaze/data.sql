
-- DINO RUN: VZOROVA DATA

PRAGMA foreign_keys = ON;

-- 1. Uzivatele
INSERT INTO "user" (id, jmeno, heslo) VALUES
(1, 'Petr', 'hash_petr_123'),
(2, 'Martin', 'hash_martin_456'),
(3, 'Jakub', 'hash_jakub_789');


-- 2. Nastaveni ovladani
INSERT INTO nastaveni (id, user_id, key_binds) VALUES
(1, 1, 'SPACE=jump'),
(2, 2, 'W=jump'),
(3, 3, 'SPACE=jump');


-- 3. Zaznamy her
INSERT INTO hra (id, user_id, score, cas, vytvoreno) VALUES
(1, 1, 150, 45, '2026-12-20 14:30:00'),
(2, 1, 320, 90, '2026-12-21 16:15:00'),
(3, 2, 85, 30, '2026-12-21 17:00:00'),
(4, 2, 210, 65, '2026-12-22 12:20:00'),
(5, 3, 450, 120, '2026-12-22 18:45:00'),
(6, 3, 100, 40, '2026-12-23 10:00:00');


-- 4. Tagy
INSERT INTO tag (id, nazev) VALUES
(1, 'Osobni rekord'),
(2, 'Rychla hra'),
(3, 'Dlouha hra');


-- 5. Propojeni her a tagu
INSERT INTO hra_tag (tag_id, hra_id) VALUES
(1, 2),
(1, 5),
(2, 1),
(2, 3),
(3, 4),
(3, 5),
(2, 6);
