"""Hlavní modul hry Dino Run (Pygame + napojení na SQLite databázi).

Obsahuje:
- hlavní menu s zadáním přezdívky hráče,
- nastavení klávesy pro skok (synchronizované s tabulkou nastaveni) a štítku hry,
- herní smyčku s pohybem dinosaura, překážkami, skóre a detekcí kolize,
- obrazovku Game Over s uložením výsledku do tabulky hra (a volitelně hra_tag).
"""

from pathlib import Path
import random
import sqlite3
import sys
import pygame

# Umožní import modulu db jak při spuštění `python src/main.py`, tak z jiného adresáře
SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import db  # noqa: E402

# Inicializace Pygame a okna
pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
GROUND_Y = 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Dino Run")

clock = pygame.time.Clock()
FPS = 60

# Barevná paleta sladěná s webovým rozhraním
BG_COLOR = (26, 26, 26)
PANEL_COLOR = (34, 34, 34)
TEXT_COLOR = (240, 240, 240)
MUTED_TEXT = (160, 160, 160)
BTN_DEFAULT = (50, 50, 50)
BTN_HOVER = (92, 184, 92)
BTN_TEXT = (255, 255, 255)
BORDER_COLOR = (70, 70, 70)
GROUND_COLOR = (90, 90, 90)
DINO_COLOR = (92, 184, 92)
DINO_EYE_COLOR = (26, 26, 26)
CACTUS_COLOR = (168, 102, 50)
DANGER_COLOR = (244, 67, 54)
INPUT_ACTIVE_BORDER = (92, 184, 92)

# Fonty
font_title = pygame.font.SysFont("Courier New", 42, bold=True)
font_btn = pygame.font.SysFont("Courier New", 24, bold=True)
font_info = pygame.font.SysFont("Courier New", 19)
font_small = pygame.font.SysFont("Courier New", 15)

# Mapování databázových hodnot key_binds na názvy a konstanty kláves Pygame
KEY_OPTIONS = [
    ("SPACE", "SPACE", pygame.K_SPACE),
    ("UP_ARROW", "UP ARROW", pygame.K_UP),
    ("W", "W", pygame.K_w),
]
TAG_OPTIONS = ["Casual", "Speedrun", "Hardcore"]


def get_key_label(key_code_str: str) -> str:
    """Vrátí uživatelský popisek klávesy podle její hodnoty v databázi."""
    for db_val, label, _ in KEY_OPTIONS:
        if db_val == key_code_str:
            return label
    return "SPACE"


def get_pygame_key(key_code_str: str) -> int:
    """Převede hodnotu key_binds z databáze na konstantu klávesy Pygame."""
    for db_val, _, pg_key in KEY_OPTIONS:
        if db_val == key_code_str:
            return pg_key
    return pygame.K_SPACE


class Button:
    """Jednoduché interaktivní tlačítko s hover efektem a callback funkcí."""

    def __init__(self, text, x, y, width, height, callback):
        """Inicializuje polohu, rozměr, text a obslužnou funkci tlačítka."""
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.callback = callback
        self.is_hovered = False

    def update(self, mouse_pos):
        """Aktualizuje stav najetí myši nad tlačítko."""
        self.is_hovered = self.rect.collidepoint(mouse_pos)

    def draw(self, surface):
        """Vykreslí tlačítko včetně rámečku a vycentrovaného popisku."""
        color = BTN_HOVER if self.is_hovered else BTN_DEFAULT
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        pygame.draw.rect(surface, BORDER_COLOR, self.rect, width=2, border_radius=8)

        text_surf = font_btn.render(self.text, True, BTN_TEXT)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def handle_event(self, event):
        """Zavolá callback při kliknutí levým tlačítkem myši."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.is_hovered and self.callback:
                self.callback()


class Dinosaur:
    """Hráčova postava dinosaura se skokem, gravitací a jednoduchou animací běhu."""

    WIDTH = 44
    HEIGHT = 54
    GRAVITY = 0.85
    JUMP_VELOCITY = -15.5

    def __init__(self, x: int = 110):
        """Nastaví počáteční polohu dinosaura na zemi."""
        self.x = x
        self.y = float(GROUND_Y - self.HEIGHT)
        self.vy = 0.0
        self.on_ground = True
        self.anim_timer = 0
        self.rect = pygame.Rect(self.x, int(self.y), self.WIDTH, self.HEIGHT)

    def reset(self):
        """Vrátí dinosaura do výchozí polohy před novým kolem."""
        self.y = float(GROUND_Y - self.HEIGHT)
        self.vy = 0.0
        self.on_ground = True
        self.anim_timer = 0
        self._sync_rect()

    def jump(self):
        """Provede skok, pokud dinosaurus stojí na zemi."""
        if self.on_ground:
            self.vy = self.JUMP_VELOCITY
            self.on_ground = False

    def update(self):
        """Aplikuje gravitaci, aktualizuje polohu i animační čítač běhu."""
        self.vy += self.GRAVITY
        self.y += self.vy

        floor_y = float(GROUND_Y - self.HEIGHT)
        if self.y >= floor_y:
            self.y = floor_y
            self.vy = 0.0
            self.on_ground = True

        self.anim_timer = (self.anim_timer + 1) % 16
        self._sync_rect()

    def _sync_rect(self):
        """Synchronizuje kolizní obdélník s aktuální pozicí (mírně zúžený pro férovou kolizi)."""
        self.rect = pygame.Rect(self.x + 6, int(self.y) + 4, self.WIDTH - 12, self.HEIGHT - 6)

    def draw(self, surface):
        """Vykreslí stylizovaného retro dinosaura."""
        base_x = self.x
        base_y = int(self.y)

        # Tělo a ocas
        pygame.draw.rect(surface, DINO_COLOR, (base_x + 8, base_y + 18, 28, 24), border_radius=4)
        pygame.draw.rect(surface, DINO_COLOR, (base_x, base_y + 24, 10, 10), border_radius=2)
        # Hlava a oko
        pygame.draw.rect(surface, DINO_COLOR, (base_x + 18, base_y, 26, 20), border_radius=4)
        pygame.draw.rect(surface, DINO_EYE_COLOR, (base_x + 34, base_y + 5, 4, 4))
        # Malá přední ruka
        pygame.draw.rect(surface, DINO_COLOR, (base_x + 34, base_y + 26, 8, 5))

        # Animace nohou při běhu na zemi
        if self.on_ground and self.anim_timer < 8:
            pygame.draw.rect(surface, DINO_COLOR, (base_x + 12, base_y + 42, 7, 12))
            pygame.draw.rect(surface, DINO_COLOR, (base_x + 25, base_y + 42, 7, 7))
        elif self.on_ground:
            pygame.draw.rect(surface, DINO_COLOR, (base_x + 12, base_y + 42, 7, 7))
            pygame.draw.rect(surface, DINO_COLOR, (base_x + 25, base_y + 42, 7, 12))
        else:
            pygame.draw.rect(surface, DINO_COLOR, (base_x + 12, base_y + 42, 7, 10))
            pygame.draw.rect(surface, DINO_COLOR, (base_x + 25, base_y + 42, 7, 10))


class Obstacle:
    """Zemní překážka (kaktus) pohybující se zprava doleva."""

    def __init__(self, x: int, width: int, height: int):
        """Vytvoří kaktus na dané souřadnici x se zvolenou velikostí."""
        self.x = float(x)
        self.width = width
        self.height = height
        self.y = GROUND_Y - height
        self.rect = pygame.Rect(int(self.x), self.y, self.width, self.height)

    def update(self, speed: float):
        """Posune překážku doleva aktuální rychlostí hry."""
        self.x -= speed
        self.rect.x = int(self.x)

    def is_offscreen(self) -> bool:
        """Vrátí True, jakmile překážka opustí levou hranu okna."""
        return self.x + self.width < -20

    def draw(self, surface):
        """Vykreslí kaktus se dvěma postranními rameny."""
        cx = int(self.x)
        pygame.draw.rect(surface, CACTUS_COLOR, (cx, self.y, self.width, self.height), border_radius=3)
        if self.width >= 24:
            pygame.draw.rect(surface, CACTUS_COLOR, (cx - 6, self.y + 12, 8, 6), border_radius=2)
            pygame.draw.rect(surface, CACTUS_COLOR, (cx - 6, self.y + 6, 5, 10), border_radius=2)
            pygame.draw.rect(surface, CACTUS_COLOR, (cx + self.width - 2, self.y + 16, 8, 6), border_radius=2)
            pygame.draw.rect(surface, CACTUS_COLOR, (cx + self.width + 1, self.y + 8, 5, 12), border_radius=2)


# ---------------------------------------------------------------------------
# Globální stav aplikace a herní proměnné
# ---------------------------------------------------------------------------
current_view = "menu"  # "menu", "options", "game", "game_over"
player_name = "petr"   # výchozí hráč z databaze/data.sql
input_active = False
player_id = None
db_status_message = ""
db_status_color = MUTED_TEXT

current_jump_key = "SPACE"
key_index = 0
selected_tag = "Casual"
tag_index = 0

dino = Dinosaur()
obstacles: list[Obstacle] = []
game_speed = 6.5
score = 0.0
elapsed_ms = 0
spawn_cooldown = 0
ground_offset = 0
last_save_message = ""
last_save_color = MUTED_TEXT
final_score = 0
final_time_s = 0

# Pole pro zadání přezdívky v hlavním menu
name_input_rect = pygame.Rect((SCREEN_WIDTH - 280) // 2, 185, 280, 40)


def sync_player_from_db():
    """Načte hráče a jeho uloženou klávesu skoku z databáze SQLite."""
    global player_id, current_jump_key, key_index, db_status_message, db_status_color
    try:
        user = db.get_user_by_username(player_name)
    except sqlite3.Error as exc:
        player_id = None
        db_status_message = f"Chyba DB: {exc}"
        db_status_color = DANGER_COLOR
        return

    if user is None:
        player_id = None
        db_status_message = "Hráč není v DB – registruj se na webu."
        db_status_color = DANGER_COLOR
        return

    player_id = int(user["id"])
    kb = user["key_binds"]
    for idx, (db_val, _, _) in enumerate(KEY_OPTIONS):
        if db_val == kb:
            key_index = idx
            current_jump_key = db_val
            break
    db_status_message = f"Připojen hráč: {user['jmeno']} (DB OK)"
    db_status_color = BTN_HOVER


def spawn_obstacle():
    """Vytvoří novou překážku vpravo mimo obrazovku s náhodnou velikostí."""
    width = random.choice([22, 26, 30, 36])
    height = random.choice([38, 48, 56])
    obstacles.append(Obstacle(SCREEN_WIDTH + 30, width, height))


def reset_game_state():
    """Připraví proměnné pro nové herní kolo."""
    global obstacles, game_speed, score, elapsed_ms, spawn_cooldown
    global ground_offset, last_save_message, final_score, final_time_s
    dino.reset()
    obstacles = []
    game_speed = 6.5
    score = 0.0
    elapsed_ms = 0
    spawn_cooldown = 75
    ground_offset = 0
    last_save_message = ""
    final_score = 0
    final_time_s = 0


def handle_game_over():
    """Ukončí aktuální běh a pokusí se uložit výsledek do databáze SQLite."""
    global current_view, final_score, final_time_s, last_save_message, last_save_color
    current_view = "game_over"
    final_score = int(score)
    final_time_s = max(1, elapsed_ms // 1000)

    if player_id is None:
        last_save_message = "Skóre neuloženo: hráč není registrován v DB."
        last_save_color = DANGER_COLOR
        return

    try:
        db.save_game_score(player_id, final_score, final_time_s, selected_tag)
        last_save_message = f"Skóre {final_score} uloženo do DB (štítek: {selected_tag})."
        last_save_color = BTN_HOVER
    except sqlite3.Error as exc:
        last_save_message = f"Chyba při ukládání do DB: {exc}"
        last_save_color = DANGER_COLOR


def action_start():
    """Spustí novou hru po synchronizaci hráče a nastavení z DB."""
    global current_view
    sync_player_from_db()
    reset_game_state()
    current_view = "game"


def action_options():
    """Otevře obrazovku nastavení klávesy a štítku hry."""
    global current_view
    sync_player_from_db()
    current_view = "options"


def action_exit():
    """Bezpečně ukončí Pygame a celou aplikaci."""
    pygame.quit()
    sys.exit()


def action_back():
    """Vrátí uživatele do hlavního menu."""
    global current_view
    current_view = "menu"


def toggle_key():
    """Přepne klávesu pro skok a uloží změnu do DB, pokud je hráč přihlášen."""
    global key_index, current_jump_key, db_status_message, db_status_color
    key_index = (key_index + 1) % len(KEY_OPTIONS)
    current_jump_key = KEY_OPTIONS[key_index][0]

    if player_id is not None:
        try:
            db.update_user_key_bind(player_id, current_jump_key)
            db_status_message = f"Klávesa uložena do DB: {get_key_label(current_jump_key)}"
            db_status_color = BTN_HOVER
        except sqlite3.Error as exc:
            db_status_message = f"Chyba uložení klávesy: {exc}"
            db_status_color = DANGER_COLOR


def toggle_tag():
    """Cyklicky přepne štítek, který se uloží k další odehrané hře."""
    global tag_index, selected_tag
    tag_index = (tag_index + 1) % len(TAG_OPTIONS)
    selected_tag = TAG_OPTIONS[tag_index]


# Definice tlačítek pro jednotlivé obrazovky
btn_w, btn_h = 260, 48
start_x = (SCREEN_WIDTH - btn_w) // 2

menu_buttons = [
    Button("START", start_x, 265, btn_w, btn_h, action_start),
    Button("OPTIONS", start_x, 328, btn_w, btn_h, action_options),
    Button("EXIT", start_x, 391, btn_w, btn_h, action_exit),
]

options_buttons = [
    Button("ZMĚNIT KLÁVESU", start_x, 245, btn_w, btn_h, toggle_key),
    Button("ZMĚNIT ŠTÍTEK", start_x, 308, btn_w, btn_h, toggle_tag),
    Button("ZPĚT", start_x, 380, btn_w, btn_h, action_back),
]

game_over_buttons = [
    Button("HRÁT ZNOVU", start_x, 290, btn_w, btn_h, action_start),
    Button("ZPĚT DO MENU", start_x, 355, btn_w, btn_h, action_back),
]


def draw_ground():
    """Vykreslí zem a jednoduchý posouvající se vzorek terénu."""
    pygame.draw.line(screen, GROUND_COLOR, (0, GROUND_Y), (SCREEN_WIDTH, GROUND_Y), 3)
    for x in range(-40, SCREEN_WIDTH + 40, 40):
        tick_x = x - (ground_offset % 40)
        pygame.draw.line(screen, BORDER_COLOR, (tick_x, GROUND_Y + 10), (tick_x + 14, GROUND_Y + 10), 2)


def update_game(dt_ms: int):
    """Aktualizuje fyziku, překážky, skóre a kontroluje kolize v aktivní hře."""
    global game_speed, score, elapsed_ms, spawn_cooldown, ground_offset

    elapsed_ms += dt_ms
    # Skóre roste plynule s uběhlým časem a postupně zrychluje hru
    score += dt_ms * 0.015 * (game_speed / 6.5)
    game_speed = min(13.5, 6.5 + score * 0.004)
    ground_offset = int(ground_offset + game_speed)

    dino.update()

    spawn_cooldown -= 1
    if spawn_cooldown <= 0:
        spawn_obstacle()
        # Interval mezi kaktusy se s rychlostí mírně zkracuje
        min_gap = max(48, int(92 - game_speed * 3))
        max_gap = max(72, int(135 - game_speed * 3))
        spawn_cooldown = random.randint(min_gap, max_gap)

    for obs in list(obstacles):
        obs.update(game_speed)
        if dino.rect.colliderect(obs.rect):
            handle_game_over()
            return
        if obs.is_offscreen():
            obstacles.remove(obs)


def render_menu(mouse_pos):
    """Vykreslí hlavní menu včetně vstupního pole pro přezdívku hráče."""
    title = font_title.render("DINO RUN", True, BTN_HOVER)
    screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 85)))

    subtitle = font_info.render("Hlavní menu (klikni na pole a zadej hráče)", True, MUTED_TEXT)
    screen.blit(subtitle, subtitle.get_rect(center=(SCREEN_WIDTH // 2, 130)))

    label = font_small.render("Hráč:", True, TEXT_COLOR)
    screen.blit(label, (name_input_rect.x, name_input_rect.y - 22))

    # Vstupní pole pro jméno hráče
    border = INPUT_ACTIVE_BORDER if input_active else BORDER_COLOR
    pygame.draw.rect(screen, PANEL_COLOR, name_input_rect, border_radius=6)
    pygame.draw.rect(screen, border, name_input_rect, width=2, border_radius=6)
    cursor = "|" if input_active and (pygame.time.get_ticks() // 450) % 2 == 0 else ""
    name_surf = font_info.render(player_name + cursor, True, TEXT_COLOR)
    screen.blit(name_surf, (name_input_rect.x + 12, name_input_rect.y + 9))

    status_surf = font_small.render(db_status_message, True, db_status_color)
    screen.blit(status_surf, status_surf.get_rect(center=(SCREEN_WIDTH // 2, 244)))

    for btn in menu_buttons:
        btn.update(mouse_pos)
        btn.draw(screen)


def render_options(mouse_pos):
    """Vykreslí podmenu nastavení ovládání a herního štítku."""
    title = font_title.render("OPTIONS", True, BTN_HOVER)
    screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 85)))

    info_key = font_info.render(f"Klávesa pro skok: [ {get_key_label(current_jump_key)} ]", True, TEXT_COLOR)
    screen.blit(info_key, info_key.get_rect(center=(SCREEN_WIDTH // 2, 155)))

    info_tag = font_info.render(f"Štítek hry (tag): [ {selected_tag} ]", True, TEXT_COLOR)
    screen.blit(info_tag, info_tag.get_rect(center=(SCREEN_WIDTH // 2, 192)))

    status_surf = font_small.render(db_status_message, True, db_status_color)
    screen.blit(status_surf, status_surf.get_rect(center=(SCREEN_WIDTH // 2, 224)))

    for btn in options_buttons:
        btn.update(mouse_pos)
        btn.draw(screen)


def render_game():
    """Vykreslí aktivní herní scénu (dinosaurus, kaktusy, zem, HUD)."""
    draw_ground()
    dino.draw(screen)
    for obs in obstacles:
        obs.draw(screen)

    score_surf = font_info.render(f"Skóre: {int(score):05d}", True, TEXT_COLOR)
    screen.blit(score_surf, (SCREEN_WIDTH - 200, 20))

    time_surf = font_small.render(f"Čas: {elapsed_ms // 1000} s  |  Tag: {selected_tag}", True, MUTED_TEXT)
    screen.blit(time_surf, (SCREEN_WIDTH - 260, 48))

    hud_left = font_small.render(
        f"Hráč: {player_name}  |  Skok: {get_key_label(current_jump_key)}  |  ESC: menu",
        True,
        MUTED_TEXT,
    )
    screen.blit(hud_left, (20, 22))


def render_game_over(mouse_pos):
    """Vykreslí scénu konce hry s výsledkem a stavem uložení do DB."""
    draw_ground()
    dino.draw(screen)
    for obs in obstacles:
        obs.draw(screen)

    # Poloprůhledné ztmavení pozadí pro dobrou čitelnost výsledku
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 175))
    screen.blit(overlay, (0, 0))

    title = font_title.render("GAME OVER", True, DANGER_COLOR)
    screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 125)))

    summary = font_info.render(f"Skóre: {final_score}   |   Čas: {final_time_s} s", True, TEXT_COLOR)
    screen.blit(summary, summary.get_rect(center=(SCREEN_WIDTH // 2, 185)))

    save_surf = font_small.render(last_save_message, True, last_save_color)
    screen.blit(save_surf, save_surf.get_rect(center=(SCREEN_WIDTH // 2, 225)))

    hint = font_small.render("Tip: stiskni R nebo skokovou klávesu pro rychlý restart", True, MUTED_TEXT)
    screen.blit(hint, hint.get_rect(center=(SCREEN_WIDTH // 2, 255)))

    for btn in game_over_buttons:
        btn.update(mouse_pos)
        btn.draw(screen)


def main():
    """Hlavní vstupní bod aplikace – inicializuje DB a spouští herní smyčku."""
    global current_view, input_active, player_name

    # Automatické vytvoření a inicializace SQLite databáze při prvním spuštění
    try:
        db.init_db(seed_sample_data=True)
        sync_player_from_db()
    except sqlite3.Error as exc:
        print(f"Varování: databázi se nepodařilo inicializovat ({exc}).")

    running = True
    while running:
        dt_ms = clock.tick(FPS)
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if input_active:
                        input_active = False
                        sync_player_from_db()
                    elif current_view != "menu":
                        action_back()
                    else:
                        running = False
                elif current_view == "menu" and input_active:
                    if event.key == pygame.K_RETURN:
                        input_active = False
                        sync_player_from_db()
                    elif event.key == pygame.K_BACKSPACE:
                        player_name = player_name[:-1]
                    elif len(player_name) < 24 and event.unicode.isprintable():
                        player_name += event.unicode
                elif current_view == "game":
                    if event.key == get_pygame_key(current_jump_key):
                        dino.jump()
                elif current_view == "game_over":
                    if event.key in (pygame.K_r, get_pygame_key(current_jump_key)):
                        action_start()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and current_view == "menu":
                was_active = input_active
                input_active = name_input_rect.collidepoint(event.pos)
                if was_active and not input_active:
                    sync_player_from_db()

            # Zpracování kliknutí na tlačítka podle aktivního pohledu
            if current_view == "menu":
                for btn in menu_buttons:
                    btn.handle_event(event)
            elif current_view == "options":
                for btn in options_buttons:
                    btn.handle_event(event)
            elif current_view == "game_over":
                for btn in game_over_buttons:
                    btn.handle_event(event)

        if current_view == "game":
            update_game(dt_ms)

        screen.fill(BG_COLOR)

        if current_view == "menu":
            render_menu(mouse_pos)
        elif current_view == "options":
            render_options(mouse_pos)
        elif current_view == "game":
            render_game()
        elif current_view == "game_over":
            render_game_over(mouse_pos)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
