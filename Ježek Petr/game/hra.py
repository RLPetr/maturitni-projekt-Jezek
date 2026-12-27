import pygame
import random

from .nastaveni import SIRKA, VYSKA, FPS, BILA, CERNA, CESTA_OBRAZKY
from .menu import zobraz_menu, zobraz_game_over
from .hrac import Hrac
from .kaktusy import Kaktusy
from .zem import Zem
from .prihlaseni import prihlaseni
from src.db import uloz_vysledek


def spust_hru():
    """Spusti prihlaseni a hlavni herni smycku."""

    pygame.init()

    obrazovka = pygame.display.set_mode((SIRKA, VYSKA))
    pygame.display.set_caption("Dino Run")

    hodiny = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 30)

    # Prihlaseni hrace
    user_id = prihlaseni(obrazovka, font)

    if user_id is None:
        pygame.quit()
        return

    # Nacteni pozadi
    pozadi = pygame.image.load(
        CESTA_OBRAZKY + "/pozadi.png"
    ).convert()

    pozadi = pygame.transform.scale(pozadi, (SIRKA, VYSKA))

    # Vytvoreni hernich objektu
    hrac = Hrac()
    kaktus = Kaktusy()
    # zem = Zem()

    stav = "menu"
    skore = 0
    rychlost = 5
    cas_hry = 0

    bezi = True

    # Hlavni herni smycka
    while bezi:
        cas = hodiny.tick(FPS)

        # Zpracovani udalosti
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                bezi = False

            if udalost.type == pygame.KEYDOWN:
                if stav == "menu" and udalost.key == pygame.K_SPACE:
                    stav = "hra"

                elif stav == "hra" and udalost.key == pygame.K_SPACE:
                    hrac.skok()

                elif stav == "konec" and udalost.key == pygame.K_r:
                    hrac = Hrac()
                    kaktus = Kaktusy()
                    skore = 0
                    rychlost = 5
                    cas_hry = 0
                    stav = "hra"

        # Vykresleni pozadi
        obrazovka.blit(pozadi, (0, 0))

        # Hlavni menu
        if stav == "menu":
            zobraz_menu(obrazovka, font)

        # Prubeh hry
        elif stav == "hra":
            cas_hry += cas

            hrac.aktualizuj(cas)
            kaktus.aktualizuj(rychlost)
            # zem.aktualizuj()

            skore += 1
            rychlost = 5 + skore // 500

            # Kontrola kolize
            if kaktus.kolize(hrac):
                stav = "konec"

                # Ulozeni vysledku do databaze
                uloz_vysledek(
                    user_id,
                    skore // 10,
                    cas_hry // 1000
                )

            # Vykresleni hernich objektu
            hrac.vykresli(obrazovka)
            kaktus.vykresli(obrazovka)
            # zem.vykresli(obrazovka)

            # Zobrazeni skore
            text_skore = font.render(
                f"Skore: {skore // 10}", True, CERNA
            )
            obrazovka.blit(text_skore, (20, 20))

        # Konec hry
        elif stav == "konec":
            zobraz_game_over(obrazovka, font, skore // 10)

        pygame.display.flip()

    pygame.quit()