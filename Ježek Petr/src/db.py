"""Sdílená databázová vrstva (SQLite 3) pro hru Dino Run i webovou aplikaci Flask.

Zajišťuje inicializaci schématu a vzorových dat, práci s uživateli,
ukládání nastavení ovládání, zápis odehraných her a výběrové dotazy pro web.
Všechny dotazy používají parametrizovaný zápis (ochrana proti SQL injection).
"""

from pathlib import Path
import sqlite3
from typing import Optional

# Výchozí cesty relativně ke kořenové složce projektu ("Ježek Petr")
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_DIR = PROJECT_ROOT / "databaze"
DB_PATH = DB_DIR / "dino_run.db"
SCHEMA_PATH = DB_DIR / "schema.sql"
DATA_PATH = DB_DIR / "data.sql"

# Povolené hodnoty kláves pro skok (shodné s CHECK omezením v schema.sql)
VALID_KEY_BINDS = ("SPACE", "UP_ARROW", "W")


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    """Otevře připojení k SQLite databázi se zapnutou kontrolou cizích klíčů."""
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db(db_path: Path = DB_PATH, seed_sample_data: bool = True) -> None:
    """Vytvoří tabulky podle schema.sql a při prázdné databázi vloží data.sql."""
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
    with get_connection(db_path) as conn:
        conn.executescript(schema_sql)
        if seed_sample_data:
            user_count = conn.execute("SELECT COUNT(*) FROM user;").fetchone()[0]
            if user_count == 0 and DATA_PATH.exists():
                data_sql = DATA_PATH.read_text(encoding="utf-8")
                conn.executescript(data_sql)
        conn.commit()


def get_user_by_username(username: str, db_path: Path = DB_PATH) -> Optional[sqlite3.Row]:
    """Vyhledá uživatele podle přezdívky včetně jeho nastavení kláves."""
    username = username.strip()
    if not username:
        return None
    with get_connection(db_path) as conn:
        return conn.execute(
            """
            SELECT u.id, u.jmeno, u.heslo, COALESCE(n.key_binds, 'SPACE') AS key_binds
            FROM user AS u
            LEFT JOIN nastaveni AS n ON u.id = n.id
            WHERE u.jmeno = ?;
            """,
            (username,),
        ).fetchone()


def get_user_by_id(user_id: int, db_path: Path = DB_PATH) -> Optional[sqlite3.Row]:
    """Vyhledá uživatele podle primárního klíče včetně nastavení kláves."""
    with get_connection(db_path) as conn:
        return conn.execute(
            """
            SELECT u.id, u.jmeno, COALESCE(n.key_binds, 'SPACE') AS key_binds
            FROM user AS u
            LEFT JOIN nastaveni AS n ON u.id = n.id
            WHERE u.id = ?;
            """,
            (user_id,),
        ).fetchone()


def create_user(
    username: str,
    password_hash: str,
    key_binds: str = "SPACE",
    db_path: Path = DB_PATH,
) -> int:
    """Vytvoří nového uživatele a jeho výchozí nastavení v jedné transakci.

    Vrací ID nově založeného uživatele. Při duplicitním jméně vyvolá
    sqlite3.IntegrityError.
    """
    username = username.strip()
    if key_binds not in VALID_KEY_BINDS:
        key_binds = "SPACE"

    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "INSERT INTO user (jmeno, heslo) VALUES (?, ?);",
            (username, password_hash),
        )
        user_id = cursor.lastrowid
        conn.execute(
            "INSERT INTO nastaveni (id, key_binds) VALUES (?, ?);",
            (user_id, key_binds),
        )
        conn.commit()
        return int(user_id)


def update_user_key_bind(user_id: int, key_binds: str, db_path: Path = DB_PATH) -> None:
    """Uloží (vloží nebo aktualizuje) zvolenou klávesu pro skok daného hráče."""
    if key_binds not in VALID_KEY_BINDS:
        raise ValueError(f"Neplatná klávesa: {key_binds}")

    with get_connection(db_path) as conn:
        conn.execute(
            """
            INSERT INTO nastaveni (id, key_binds)
            VALUES (?, ?)
            ON CONFLICT(id) DO UPDATE SET key_binds = excluded.key_binds;
            """,
            (user_id, key_binds),
        )
        conn.commit()


def save_game_score(
    user_id: int,
    score: int,
    elapsed_seconds: int,
    tag_name: Optional[str] = None,
    db_path: Path = DB_PATH,
) -> int:
    """Uloží odehranou hru do tabulky hra a volitelně jí přiřadí štítek (hra_tag)."""
    score = max(0, int(score))
    elapsed_seconds = max(0, int(elapsed_seconds))

    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "INSERT INTO hra (user_id, score, cas) VALUES (?, ?, ?);",
            (user_id, score, elapsed_seconds),
        )
        hra_id = int(cursor.lastrowid)

        if tag_name:
            tag_row = conn.execute(
                "SELECT id FROM tag WHERE nazev = ?;",
                (tag_name,),
            ).fetchone()
            if tag_row:
                conn.execute(
                    "INSERT OR IGNORE INTO hra_tag (hra_id, tag_id) VALUES (?, ?);",
                    (hra_id, tag_row["id"]),
                )

        conn.commit()
        return hra_id


def add_tag_to_game(
    hra_id: int,
    user_id: int,
    tag_name: str,
    db_path: Path = DB_PATH,
) -> bool:
    """Přiřadí štítek konkrétní hře patřící přihlášenému uživateli."""
    with get_connection(db_path) as conn:
        game_row = conn.execute(
            "SELECT id FROM hra WHERE id = ? AND user_id = ?;",
            (hra_id, user_id),
        ).fetchone()
        tag_row = conn.execute(
            "SELECT id FROM tag WHERE nazev = ?;",
            (tag_name,),
        ).fetchone()
        if not game_row or not tag_row:
            return False

        conn.execute(
            "INSERT OR IGNORE INTO hra_tag (hra_id, tag_id) VALUES (?, ?);",
            (hra_id, tag_row["id"]),
        )
        conn.commit()
        return True


def get_top_scores(
    limit: int = 10,
    search: str = "",
    tag_name: str = "",
    db_path: Path = DB_PATH,
) -> list[sqlite3.Row]:
    """Vrátí žebříček her pomocí JOIN, volitelného WHERE/LIKE a ORDER BY."""
    conditions = []
    params: list[object] = []

    search = search.strip()
    if search:
        conditions.append("u.jmeno LIKE ?")
        params.append(f"%{search}%")

    tag_name = tag_name.strip()
    if tag_name:
        conditions.append(
            """
            EXISTS (
                SELECT 1
                FROM hra_tag AS ht2
                INNER JOIN tag AS t2 ON ht2.tag_id = t2.id
                WHERE ht2.hra_id = h.id AND t2.nazev = ?
            )
            """
        )
        params.append(tag_name)

    where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    params.append(int(limit))

    query = f"""
        SELECT
            h.id AS hra_id,
            u.jmeno AS hrac,
            h.score AS skore,
            h.cas AS cas_s,
            h.vytvoreno AS datum,
            COALESCE(GROUP_CONCAT(t.nazev, ', '), 'bez štítku') AS stitky
        FROM hra AS h
        INNER JOIN user AS u ON h.user_id = u.id
        LEFT JOIN hra_tag AS ht ON h.id = ht.hra_id
        LEFT JOIN tag AS t ON ht.tag_id = t.id
        {where_clause}
        GROUP BY h.id, u.jmeno, h.score, h.cas, h.vytvoreno
        ORDER BY h.score DESC, h.cas ASC
        LIMIT ?;
    """

    with get_connection(db_path) as conn:
        return conn.execute(query, params).fetchall()


def get_all_tags(db_path: Path = DB_PATH) -> list[sqlite3.Row]:
    """Vrátí seznam všech štítků seřazený podle ID."""
    with get_connection(db_path) as conn:
        return conn.execute("SELECT id, nazev FROM tag ORDER BY id ASC;").fetchall()


def get_player_games(user_id: int, limit: int = 10, db_path: Path = DB_PATH) -> list[sqlite3.Row]:
    """Vrátí poslední odehrané hry konkrétního hráče včetně jejich štítků."""
    with get_connection(db_path) as conn:
        return conn.execute(
            """
            SELECT
                h.id AS hra_id,
                h.score AS skore,
                h.cas AS cas_s,
                h.vytvoreno AS datum,
                COALESCE(GROUP_CONCAT(t.nazev, ', '), 'bez štítku') AS stitky
            FROM hra AS h
            LEFT JOIN hra_tag AS ht ON h.id = ht.hra_id
            LEFT JOIN tag AS t ON ht.tag_id = t.id
            WHERE h.user_id = ?
            GROUP BY h.id, h.score, h.cas, h.vytvoreno
            ORDER BY h.id DESC
            LIMIT ?;
            """,
            (user_id, int(limit)),
        ).fetchall()


def get_player_summary(db_path: Path = DB_PATH) -> list[sqlite3.Row]:
    """Vrátí souhrnné statistiky jednotlivých hráčů (GROUP BY + agregace)."""
    with get_connection(db_path) as conn:
        return conn.execute(
            """
            SELECT
                u.jmeno AS hrac,
                COUNT(h.id) AS pocet_her,
                COALESCE(MAX(h.score), 0) AS nejlepsi_skore,
                COALESCE(ROUND(AVG(h.score), 1), 0) AS prumerne_skore,
                COALESCE(SUM(h.cas), 0) AS celkovy_cas_s
            FROM user AS u
            LEFT JOIN hra AS h ON u.id = h.user_id
            GROUP BY u.id, u.jmeno
            ORDER BY nejlepsi_skore DESC, u.jmeno ASC;
            """
        ).fetchall()
