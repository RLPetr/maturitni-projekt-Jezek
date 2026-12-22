"""Webová aplikace Dino Run (Flask + SQLite 3).

Zajišťuje:
- úvodní stránku s pravidly a informacemi o projektu,
- registraci a přihlášení uživatelů s bezpečným hashováním hesel,
- zobrazení žebříčku, statistik a filtrování her z databáze SQLite,
- ovládací panel pro změnu klávesy skoku a přiřazení štítků vlastním hrám.
"""

import os
import sys

sys.dont_write_bytecode = True  # Nevytváří složku __pycache__ ani soubory .pyc

from pathlib import Path
import secrets
import sqlite3

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

# Přidání složky src/ do sys.path kvůli sdílenému databázovému modulu db.py
WEB_DIR = Path(__file__).resolve().parent
SRC_DIR = WEB_DIR.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import db  # noqa: E402

app = Flask(
    __name__,
    template_folder=str(WEB_DIR / "templates"),
    static_folder=str(WEB_DIR / "static"),
)
# Secret key pro podepisování session cookies (v produkci přes proměnnou prostředí)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)


def verify_password(stored_hash: str, password: str) -> bool:
    """Bezpečně ověří heslo vůči uloženému hashi (ošetří i zástupné demo hashe)."""
    try:
        return check_password_hash(stored_hash, password)
    except ValueError:
        return False


def get_current_user():
    """Vrátí záznam aktuálně přihlášeného uživatele ze session, nebo None."""
    user_id = session.get("user_id")
    if not user_id:
        return None
    user = db.get_user_by_id(int(user_id))
    if user is None:
        session.clear()
        return None
    return user


# Inicializace databáze při startu webové aplikace
db.init_db(seed_sample_data=True)


@app.route("/")
def index():
    """Zobrazí úvodní stránku s popisem hry a pravidly."""
    return render_template("index.html", current_user=get_current_user())


@app.route("/stats")
def stats():
    """Zobrazí TOP 10 žebříček, souhrn hráčů a seznam štítků z databáze."""
    search = request.args.get("search", "").strip()
    selected_tag = request.args.get("tag", "").strip()

    scores = db.get_top_scores(limit=10, search=search, tag_name=selected_tag)
    tags = db.get_all_tags()
    summary = db.get_player_summary()

    return render_template(
        "stats.html",
        current_user=get_current_user(),
        scores=scores,
        tags=tags,
        summary=summary,
        search=search,
        selected_tag=selected_tag,
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    """Zpracuje přihlášení existujícího uživatele i registraci nového účtu."""
    if request.method == "POST":
        action = request.form.get("action", "login")
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Vyplňte prosím uživatelské jméno i heslo.", "error")
            return render_template("login.html", current_user=get_current_user(), username=username)

        if len(username) > 24:
            flash("Uživatelské jméno může mít maximálně 24 znaků.", "error")
            return render_template("login.html", current_user=get_current_user(), username=username)

        if action == "register":
            if len(password) < 4:
                flash("Heslo musí mít alespoň 4 znaky.", "error")
                return render_template("login.html", current_user=get_current_user(), username=username)

            password_hash = generate_password_hash(password)
            try:
                user_id = db.create_user(username, password_hash, key_binds="SPACE")
            except sqlite3.IntegrityError:
                flash("Uživatelské jméno je již obsazené. Zvolte jiné.", "error")
                return render_template("login.html", current_user=get_current_user(), username=username)

            session["user_id"] = user_id
            session["username"] = username
            flash(f"Účet '{username}' byl úspěšně zaregistrován a přihlášen.", "success")
            return redirect(url_for("gameplay"))

        # Přihlášení existujícího uživatele
        user = db.get_user_by_username(username)
        if user is None or not verify_password(user["heslo"], password):
            flash("Neplatné uživatelské jméno nebo heslo.", "error")
            return render_template("login.html", current_user=get_current_user(), username=username)

        session["user_id"] = int(user["id"])
        session["username"] = user["jmeno"]
        flash(f"Vítejte zpět, {user['jmeno']}!", "success")
        return redirect(url_for("gameplay"))

    return render_template("login.html", current_user=get_current_user(), username="")


@app.route("/logout")
def logout():
    """Odhlásí uživatele vyčištěním session."""
    session.clear()
    flash("Byli jste úspěšně odhlášeni.", "success")
    return redirect(url_for("index"))


@app.route("/gameplay", methods=["GET", "POST"])
def gameplay():
    """Ovládací panel pro změnu klávesy skoku a přidání štítku ke hře."""
    current_user = get_current_user()
    tags = db.get_all_tags()

    if request.method == "POST":
        if current_user is None:
            flash("Pro uložení nastavení se nejprve přihlaste.", "error")
            return redirect(url_for("login"))

        form_type = request.form.get("form_type", "settings")

        if form_type == "settings":
            key_binds = request.form.get("key_binds", "SPACE")
            if key_binds not in db.VALID_KEY_BINDS:
                flash("Neplatná volba klávesy pro skok.", "error")
            else:
                db.update_user_key_bind(int(current_user["id"]), key_binds)
                flash(f"Klávesa pro skok uložena ({key_binds}).", "success")
                return redirect(url_for("gameplay"))

        elif form_type == "add_tag":
            hra_id_raw = request.form.get("hra_id", "")
            tag_name = request.form.get("tag", "").strip()
            try:
                hra_id = int(hra_id_raw)
            except ValueError:
                flash("Vyberte platnou hru.", "error")
                return redirect(url_for("gameplay"))

            if db.add_tag_to_game(hra_id, int(current_user["id"]), tag_name):
                flash(f"Štítek '{tag_name}' byl přiřazen ke hře #{hra_id}.", "success")
            else:
                flash("Štítek se nepodařilo přiřadit (zkontrolujte výběr).", "error")
            return redirect(url_for("gameplay"))

    player_games = db.get_player_games(int(current_user["id"])) if current_user else []
    return render_template(
        "gameplay.html",
        current_user=current_user,
        tags=tags,
        player_games=player_games,
        key_options=db.VALID_KEY_BINDS,
    )


if __name__ == "__main__":
    # Lokální vývojový server (pro učebnu VT6: python web/app.py)
    app.run(host="127.0.0.1", port=5000, debug=False)
