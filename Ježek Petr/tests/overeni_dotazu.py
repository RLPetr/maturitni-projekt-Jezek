import sqlite3
from pathlib import Path

DB_CESTA = Path(__file__).resolve().parent.parent / "databaze" / "dino_run.db"

print(DB_CESTA)
print(DB_CESTA.exists())

spojeni = sqlite3.connect(DB_CESTA)
spojeni.row_factory = sqlite3.Row

print("Pripojeni k databazi funguje!")

TEST_DB_CESTA = DB_CESTA.parent / "testovaci_dino_run.db"

testovaci_spojeni = sqlite3.connect(TEST_DB_CESTA)
spojeni.backup(testovaci_spojeni)

testovaci_spojeni.close()
spojeni.close()

print("Testovaci databaze byla vytvorena!")

testovaci_spojeni = sqlite3.connect(TEST_DB_CESTA)
testovaci_spojeni.row_factory = sqlite3.Row

# GROUP BY
dotaz = """
SELECT
    "user".jmeno,
    COUNT(hra.id) AS pocet_her
FROM "user"
LEFT JOIN hra ON "user".id = hra.user_id
GROUP BY "user".id, "user".jmeno;
"""

vysledky = testovaci_spojeni.execute(dotaz).fetchall()

for radek in vysledky:
    print(radek["jmeno"], radek["pocet_her"])

testovaci_spojeni.close()

# Znovu otevreme testovaci databazi
testovaci_spojeni = sqlite3.connect(TEST_DB_CESTA)
testovaci_spojeni.row_factory = sqlite3.Row

# LIKE
dotaz = """
SELECT *
FROM "user"
WHERE jmeno LIKE '%et%';
"""

vysledky = testovaci_spojeni.execute(dotaz).fetchall()

for radek in vysledky:
    print(radek["jmeno"])

testovaci_spojeni.close()

# Znovu otevreme testovaci databazi
testovaci_spojeni = sqlite3.connect(TEST_DB_CESTA)
testovaci_spojeni.row_factory = sqlite3.Row

# UPDATE
dotaz = """
UPDATE hra
SET score = 150
WHERE id = 1;
"""

testovaci_spojeni.execute(dotaz)
testovaci_spojeni.commit()

print("Skore bylo upraveno!")

# Overeni zmeny
vysledek = testovaci_spojeni.execute(
    "SELECT score FROM hra WHERE id = 1"
).fetchone()

print("Nove skore:", vysledek["score"])

testovaci_spojeni.close()

testovaci_spojeni = sqlite3.connect(TEST_DB_CESTA)

vysledek = testovaci_spojeni.execute(
    "SELECT * FROM tag"
).fetchall()

for radek in vysledek:
    print(radek)

testovaci_spojeni.close()

testovaci_spojeni = sqlite3.connect(TEST_DB_CESTA)

# DELETE
dotaz = """
DELETE FROM tag
WHERE id = 1;
"""

testovaci_spojeni.execute(dotaz)
testovaci_spojeni.commit()

print("Tag byl smazan!")

# Overeni smazani
vysledek = testovaci_spojeni.execute(
    "SELECT * FROM tag WHERE id = 1"
).fetchone()

print("Zbyvajici zaznam:", vysledek)

testovaci_spojeni.close()