"""Hlavní modul hry Dino Run (Pygame + SQLite 3 + obrázky z assets/images)."""

import sys
sys.dont_write_bytecode = True  # Nevytváří složku __pycache__ ani soubory .pyc

from pathlib import Path
import random
import sqlite3
import pygame

SRC_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SRC_DIR.parent
IMG_DIR = PROJECT_ROOT / "game" / "assets" / "images"
sys.path.insert(0, str(SRC_DIR))
import db  # noqa: E402

# Základní nastavení okna a barev
pygame.init()
W, H, FPS = 800, 500, 60
GROUND_Y = 368  # Horizont v obrázku pozadi.png (cca 73,6 % výšky)
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Dino Run")
clock = pygame.time.Clock()

BG, PANEL, WHITE, MUTED = (26, 26, 26), (34, 34, 34), (240, 240, 240), (170, 170, 170)
GREEN, BTN_BG, BORDER, RED = (92, 184, 92), (50, 50, 50), (75, 75, 75), (244, 67, 54)
font_big = pygame.font.SysFont("Courier New", 42, bold=True)
font_mid = pygame.font.SysFont("Courier New", 22, bold=True)
font_sm = pygame.font.SysFont("Courier New", 16)

KEYS = [("SPACE", "SPACE", pygame.K_SPACE), ("UP_ARROW", "UP ARROW", pygame.K_UP), ("W", "W", pygame.K_w)]
TAGS = ["Casual", "Speedrun", "Hardcore"]


def load_image(name, size=None, height=None):
    """Načte PNG obrázek ze složky game/assets/images a případně ho změní na velikost."""
    img = pygame.image.load(str(IMG_DIR / name)).convert_alpha()
    if size:
        return pygame.transform.smoothscale(img, size)
    if height:
        ratio = height / img.get_height()
        return pygame.transform.smoothscale(img, (int(img.get_width() * ratio), height))
    return img


# Načtení obrázků hry
BG_IMG = load_image("pozadi.png", size=(W, H))
DINO_IMGS = [load_image("dino 1.png", height=76), load_image("dino 2.png", height=76)]
CACTUS_IMGS = [load_image("kaktus 1.png", height=62), load_image("kaktus 2.png", height=66)]


class Button:
    """Jednoduché tlačítko v menu s hover efektem."""

    def __init__(self, text, y, action):
        self.text = text
        self.rect = pygame.Rect((W - 260) // 2, y, 260, 48)
        self.action = action

    def draw(self, mouse_pos):
        color = GREEN if self.rect.collidepoint(mouse_pos) else BTN_BG
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        pygame.draw.rect(screen, BORDER, self.rect, 2, border_radius=8)
        surf = font_mid.render(self.text, True, WHITE)
        screen.blit(surf, surf.get_rect(center=self.rect.center))

    def click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos):
            self.action()


class Dino:
    """Hráčova postava – řeší skok, gravitaci, animaci a kolizní obdélník."""

    def __init__(self):
        self.x, self.vy, self.frame = 100, 0.0, 0
        self.y = float(GROUND_Y - DINO_IMGS[0].get_height())
        self.on_ground = True

    def reset(self):
        self.__init__()

    def jump(self):
        if self.on_ground:
            self.vy, self.on_ground = -15.5, False

    def update(self):
        self.vy += 0.85
        self.y += self.vy
        floor = float(GROUND_Y - DINO_IMGS[0].get_height())
        if self.y >= floor:
            self.y, self.vy, self.on_ground = floor, 0.0, True
        self.frame = (self.frame + 1) % 16

    def rect(self):
        img = DINO_IMGS[0 if self.frame < 8 or not self.on_ground else 1]
        return img.get_rect(topleft=(self.x, int(self.y))).inflate(-24, -10)

    def draw(self):
        screen.blit(DINO_IMGS[0 if self.frame < 8 or not self.on_ground else 1], (self.x, int(self.y)))


class Cactus:
    """Překážka pohybující se zprava doleva."""

    def __init__(self):
        self.img = random.choice(CACTUS_IMGS)
        self.x = float(W + 30)
        self.y = GROUND_Y - self.img.get_height() + 4

    def update(self, speed):
        self.x -= speed

    def rect(self):
        return self.img.get_rect(topleft=(int(self.x), self.y)).inflate(-18, -10)

    def draw(self):
        screen.blit(self.img, (int(self.x), self.y))


# Stav aplikace a hry
view, player_name, typing, player_id = "menu", "petr", False, None
key_idx, tag_idx = 0, 0
status_msg, status_col, save_msg, save_col = "", MUTED, "", MUTED
dino, obstacles, speed, score, elapsed_ms, cooldown = Dino(), [], 6.5, 0.0, 0, 70
final_score, final_time = 0, 0
name_box = pygame.Rect((W - 280) // 2, 185, 280, 40)


def sync_player():
    """Načte hráče a jeho uloženou klávesu skoku z databáze SQLite."""
    global player_id, key_idx, status_msg, status_col
    try:
        user = db.get_user_by_username(player_name)
    except sqlite3.Error as err:
        player_id, status_msg, status_col = None, f"Chyba DB: {err}", RED
        return
    if not user:
        player_id, status_msg, status_col = None, "Hráč není v DB – registruj se na webu.", RED
        return
    player_id = int(user["id"])
    for i, (db_val, _, _) in enumerate(KEYS):
        if db_val == user["key_binds"]:
            key_idx = i
    status_msg, status_col = f"Připojen: {user['jmeno']} (DB OK)", GREEN


def start_game():
    """Spustí nové kolo a obnoví herní proměnné."""
    global view, obstacles, speed, score, elapsed_ms, cooldown, save_msg
    sync_player()
    dino.reset()
    obstacles, speed, score, elapsed_ms, cooldown, save_msg, view = [], 6.5, 0.0, 0, 70, "", "game"


def game_over():
    """Ukončí kolo a uloží skóre se štítkem do databáze."""
    global view, final_score, final_time, save_msg, save_col
    view, final_score, final_time = "game_over", int(score), max(1, elapsed_ms // 1000)
    if player_id is None:
        save_msg, save_col = "Skóre neuloženo: hráč není v DB.", RED
        return
    try:
        db.save_game_score(player_id, final_score, final_time, TAGS[tag_idx])
        save_msg, save_col = f"Skóre {final_score} uloženo (tag: {TAGS[tag_idx]}).", GREEN
    except sqlite3.Error as err:
        save_msg, save_col = f"Chyba uložení: {err}", RED


def toggle_key():
    """Přepne klávesu pro skok a uloží ji do tabulky nastaveni."""
    global key_idx, status_msg, status_col
    key_idx = (key_idx + 1) % len(KEYS)
    if player_id is not None:
        try:
            db.update_user_key_bind(player_id, KEYS[key_idx][0])
            status_msg, status_col = f"Uloženo: {KEYS[key_idx][1]}", GREEN
        except sqlite3.Error as err:
            status_msg, status_col = f"Chyba DB: {err}", RED


def toggle_tag():
    """Cyklicky mění štítek přiřazovaný ke hře."""
    global tag_idx
    tag_idx = (tag_idx + 1) % len(TAGS)


def set_view(name):
    """Přepne aktuální obrazovku (menu / options)."""
    global view
    if name == "options":
        sync_player()
    view = name


def draw_text(text, font, color, center_y):
    """Vykreslí vodorovně vycentrovaný řádek textu."""
    surf = font.render(text, True, color)
    screen.blit(surf, surf.get_rect(center=(W // 2, center_y)))


def main():
    """Inicializuje DB a provozuje hlavní herní smyčku."""
    global typing, player_name, speed, score, elapsed_ms, cooldown
    db.init_db(seed_sample_data=True)
    sync_player()

    buttons = {
        "menu": [Button("START", 265, start_game), Button("OPTIONS", 328, lambda: set_view("options")), Button("EXIT", 391, lambda: (pygame.quit(), sys.exit()))],
        "options": [Button("ZMĚNIT KLÁVESU", 245, toggle_key), Button("ZMĚNIT ŠTÍTEK", 308, toggle_tag), Button("ZPĚT", 380, lambda: set_view("menu"))],
        "game_over": [Button("HRÁT ZNOVU", 290, start_game), Button("ZPĚT DO MENU", 355, lambda: set_view("menu"))],
    }

    while True:
        dt = clock.tick(FPS)
        mouse = pygame.mouse.get_pos()
        jump_key = KEYS[key_idx][2]

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if typing:
                        typing = False
                        sync_player()
                    elif view != "menu":
                        set_view("menu")
                    else:
                        return pygame.quit()
                elif view == "menu" and typing:
                    if event.key == pygame.K_RETURN:
                        typing = False
                        sync_player()
                    elif event.key == pygame.K_BACKSPACE:
                        player_name = player_name[:-1]
                    elif len(player_name) < 24 and event.unicode.isprintable():
                        player_name += event.unicode
                elif view == "game" and event.key == jump_key:
                    dino.jump()
                elif view == "game_over" and event.key in (pygame.K_r, jump_key):
                    start_game()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and view == "menu":
                was = typing
                typing = name_box.collidepoint(event.pos)
                if was and not typing:
                    sync_player()
            for btn in buttons.get(view, []):
                btn.click(event)

        if view == "game":
            elapsed_ms += dt
            score += dt * 0.015 * (speed / 6.5)
            speed = min(13.5, 6.5 + score * 0.004)
            dino.update()
            cooldown -= 1
            if cooldown <= 0:
                obstacles.append(Cactus())
                cooldown = random.randint(max(50, int(98 - speed * 3)), max(75, int(142 - speed * 3)))
            for obs in list(obstacles):
                obs.update(speed)
                if dino.rect().colliderect(obs.rect()):
                    game_over()
                    break
                if obs.x + obs.img.get_width() < -20:
                    obstacles.remove(obs)

        if view in ("game", "game_over"):
            screen.blit(BG_IMG, (0, 0))
            dino.draw()
            for obs in obstacles:
                obs.draw()
            pygame.draw.rect(screen, PANEL, (0, 0, W, 42))
            screen.blit(font_sm.render(f"Hráč: {player_name} | Skok: {KEYS[key_idx][1]} | ESC: menu", True, WHITE), (16, 12))
            right_hud = font_sm.render(f"Skóre: {int(score):05d} | {elapsed_ms // 1000} s | {TAGS[tag_idx]}", True, GREEN)
            screen.blit(right_hud, right_hud.get_rect(topright=(W - 16, 12)))
            if view == "game_over":
                overlay = pygame.Surface((W, H), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 165))
                screen.blit(overlay, (0, 0))
                draw_text("GAME OVER", font_big, RED, 125)
                draw_text(f"Skóre: {final_score} | Čas: {final_time} s", font_mid, WHITE, 185)
                draw_text(save_msg, font_sm, save_col, 225)
                draw_text("R nebo skoková klávesa = rychlý restart", font_sm, MUTED, 255)
        else:
            screen.fill(BG)
            draw_text("DINO RUN" if view == "menu" else "OPTIONS", font_big, GREEN, 85)
            if view == "menu":
                draw_text("Klikni na pole a zadej jméno hráče", font_sm, MUTED, 130)
                pygame.draw.rect(screen, PANEL, name_box, border_radius=6)
                pygame.draw.rect(screen, GREEN if typing else BORDER, name_box, 2, border_radius=6)
                cur = "|" if typing and (pygame.time.get_ticks() // 450) % 2 == 0 else ""
                screen.blit(font_mid.render(player_name + cur, True, WHITE), (name_box.x + 12, name_box.y + 8))
                draw_text(status_msg, font_sm, status_col, 244)
            else:
                draw_text(f"Klávesa pro skok: [ {KEYS[key_idx][1]} ]", font_mid, WHITE, 155)
                draw_text(f"Štítek hry: [ {TAGS[tag_idx]} ]", font_mid, WHITE, 192)
                draw_text(status_msg, font_sm, status_col, 224)

        for btn in buttons.get(view, []):
            btn.draw(mouse)
        pygame.display.flip()


if __name__ == "__main__":
    main()
