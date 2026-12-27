
import pygame
import os
from .nastaveni import SIRKA, VYSKA, CESTA_OBRAZKY, OBRAZEK_ZEME, VYSKA_ZEME


class Zem:
    def __init__(self):
        cesta = os.path.join(CESTA_OBRAZKY, OBRAZEK_ZEME)
        obrazek = pygame.image.load(cesta).convert_alpha()

        self.obrazek = pygame.transform.scale(
            obrazek, (SIRKA, VYSKA_ZEME)
        )
        self.x = 0
        self.y = VYSKA - VYSKA_ZEME
        self.rychlost = 5

    def aktualizuj(self):
        self.x -= self.rychlost

        if self.x <= -SIRKA:
            self.x = 0

    def vykresli(self, obrazovka):
        obrazovka.blit(self.obrazek, (self.x, self.y))
        obrazovka.blit(self.obrazek, (self.x + SIRKA, self.y))