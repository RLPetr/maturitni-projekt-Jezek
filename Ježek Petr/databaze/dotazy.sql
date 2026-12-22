-- Přehled výběrových dotazů (SELECT) pro databázi Dino Run (SQLite 3)
-- Pokrývá požadavky 2. fáze (JOIN, WHERE, ORDER BY) i navazující (GROUP BY, LIKE).

PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------------
-- 1. Globální TOP 10 žebříček her (INNER JOIN + ORDER BY + LIMIT)
-- Použití: zobrazení tabulky nejlepších výsledků na webu (stats.php).
-- ---------------------------------------------------------------------------
SELECT
    u.jmeno AS hrac,
    h.score AS skore,
    h.cas AS cas_s,
    h.vytvoreno AS datum
FROM hra AS h
INNER JOIN user AS u ON h.user_id = u.id
ORDER BY h.score DESC, h.cas ASC
LIMIT 10;

-- ---------------------------------------------------------------------------
-- 2. Přehled her včetně přiřazených štítků – vztah M:N (LEFT JOIN + GROUP BY)
-- Použití: detailní statistika, kde může mít jedna hra 0 až více štítků.
-- ---------------------------------------------------------------------------
SELECT
    h.id AS hra_id,
    u.jmeno AS hrac,
    h.score AS skore,
    h.cas AS cas_s,
    COALESCE(GROUP_CONCAT(t.nazev, ', '), 'bez štítku') AS stitky
FROM hra AS h
INNER JOIN user AS u ON h.user_id = u.id
LEFT JOIN hra_tag AS ht ON h.id = ht.hra_id
LEFT JOIN tag AS t ON ht.tag_id = t.id
GROUP BY h.id, u.jmeno, h.score, h.cas
ORDER BY h.score DESC;

-- ---------------------------------------------------------------------------
-- 3. Filtrování her podle konkrétního štítku (JOIN + WHERE + ORDER BY)
-- Použití: žebříček pouze pro režim 'Hardcore'.
-- ---------------------------------------------------------------------------
SELECT
    u.jmeno AS hrac,
    h.score AS skore,
    h.cas AS cas_s,
    t.nazev AS stitek
FROM hra AS h
INNER JOIN user AS u ON h.user_id = u.id
INNER JOIN hra_tag AS ht ON h.id = ht.hra_id
INNER JOIN tag AS t ON ht.tag_id = t.id
WHERE t.nazev = 'Hardcore'
ORDER BY h.score DESC;

-- ---------------------------------------------------------------------------
-- 4. Nastavení kláves konkrétního hráče (1:1 JOIN + WHERE)
-- Použití: načtení zvolené klávesy skoku po přihlášení uživatele.
-- ---------------------------------------------------------------------------
SELECT
    u.jmeno AS hrac,
    n.key_binds AS klavesa_skoku
FROM user AS u
INNER JOIN nastaveni AS n ON u.id = n.id
WHERE u.jmeno = 'speedy';

-- ---------------------------------------------------------------------------
-- 5. Souhrnné statistiky podle hráčů (GROUP BY + agregační funkce)
-- Použití: počet odehraných her, maximum a průměr skóre na hráče.
-- ---------------------------------------------------------------------------
SELECT
    u.jmeno AS hrac,
    COUNT(h.id) AS pocet_her,
    MAX(h.score) AS nejlepsi_skore,
    ROUND(AVG(h.score), 1) AS prumerne_skore,
    SUM(h.cas) AS celkovy_cas_s
FROM user AS u
LEFT JOIN hra AS h ON u.id = h.user_id
GROUP BY u.id, u.jmeno
ORDER BY nejlepsi_skore DESC;

-- ---------------------------------------------------------------------------
-- 6. Vyhledávání hráčů podle části jména (WHERE + LIKE + ORDER BY)
-- Použití: vyhledávací pole na stránce statistik.
-- ---------------------------------------------------------------------------
SELECT
    u.id,
    u.jmeno,
    n.key_binds
FROM user AS u
INNER JOIN nastaveni AS n ON u.id = n.id
WHERE u.jmeno LIKE '%dino%'
ORDER BY u.jmeno ASC;

-- ---------------------------------------------------------------------------
-- 7. Všechny hry se skóre alespoň 1000 (WHERE + ORDER BY)
-- Použití: filtr pro nejlepší výkony.
-- ---------------------------------------------------------------------------
SELECT
    u.jmeno AS hrac,
    h.score AS skore,
    h.cas AS cas_s
FROM hra AS h
INNER JOIN user AS u ON h.user_id = u.id
WHERE h.score >= 1000
ORDER BY h.score DESC, h.cas ASC;
