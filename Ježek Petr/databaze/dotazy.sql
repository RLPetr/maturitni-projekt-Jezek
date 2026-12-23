
-- DINO RUN: SQL DOTAZY

-- 1. SELECT: zobrazeni vsech uzivatelu
SELECT * FROM "user";


-- 2. WHERE: vyhledani her s konkretnim skore
SELECT *
FROM hra
WHERE score >= 100;


-- 3. ORDER BY: serazeni her od nejvyssiho skore
SELECT *
FROM hra
ORDER BY score DESC;


-- 4. JOIN: zobrazeni her spolu se jmenem uzivatele
SELECT
    hra.id,
    "user".jmeno,
    hra.score,
    hra.cas,
    hra.vytvoreno
FROM hra
JOIN "user" ON hra.user_id = "user".id;


-- 5. JOIN: zobrazeni her a jejich tagu
SELECT
    hra.id AS hra_id,
    hra.score,
    tag.nazev AS tag
FROM hra
JOIN hra_tag ON hra.id = hra_tag.hra_id
JOIN tag ON hra_tag.tag_id = tag.id;


-- 6. UPDATE: uprava skore konkretni hry
UPDATE hra
SET score = 150
WHERE id = 1;


-- 7. DELETE: smazani konkretniho tagu
DELETE FROM tag
WHERE id = 1;
