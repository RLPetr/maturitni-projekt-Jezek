
import pygame
import random

from nastaveni import SIRKA, VYSKA, FPS, BILA, CERNA, CESTA_OBRAZKY
from menu import zobraz_menu, zobraz_game_over
from hrac import Hrac
from kaktusy import Kaktusy
from zem import Zem


def spust_hru():
    pygame.init()

    obrazovka = pygame.display.set_mode((SIRKA, VYSKA))
    pygame.display.set_caption("Dino Run")

    hodiny = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 30)

    pozadi = pygame.image.load(
        CESTA_OBRAZKY + "/background.png"
    ).convert()

    pozadi = pygame.transform.scale(pozadi, (SIRKA, VYSKA))

    hrac = Hrac()
    kaktus = Kaktusy()
    zem = Zem()

    stav = "menu"
    skore = 0
    rychlost = 5

    bezi = True

    while bezi:
        cas = hodiny.tick(FPS)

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
                    stav = "hra"

        obrazovka.blit(pozadi, (0, 0))

        if stav == "menu":
            zobraz_menu(obrazovka, font)

        elif stav == "hra":
            hrac.aktualizuj(cas)
            kaktus.aktualizuj(rychlost)
            zem.aktualizuj()

            skore += 1
            rychlost = 5 + skore // 500

            if kaktus.kolize(hrac):
                stav = "konec"

            hrac.vykresli(obrazovka)
            kaktus.vykresli(obrazovka)
            zem.vykresli(obrazovka)

            text_skore = font.render(
                f"Skore: {skore // 10}", True, CERNA
            )
            obrazovka.blit(text_skore, (20, 20))

        elif stav == "konec":
            zobraz_game_over(obrazovka, font, skore // 10)

        pygame.display.flip()

    pygame.quit()
