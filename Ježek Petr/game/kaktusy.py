import pygame
import os
import random

from .nastaveni import (
    SIRKA, VYSKA, CESTA_OBRAZKY,
    OBRAZKY_KAKTUSU, VELIKOST_KAKTUSU,
    VYSKA_ZEME
)


class Kaktusy:
    def __init__(self):
        self.obrazky = []

        for soubor in OBRAZKY_KAKTUSU:
            cesta = os.path.join(CESTA_OBRAZKY, soubor)
            obrazek = pygame.image.load(cesta).convert_alpha()
            obrazek = pygame.transform.scale(obrazek, VELIKOST_KAKTUSU)
            self.obrazky.append(obrazek)

        self.obnov()

    def obnov(self):
        self.obrazek = random.choice(self.obrazky)
        self.x = SIRKA + 50
        self.y = VYSKA - VYSKA_ZEME - VELIKOST_KAKTUSU[1]

    def aktualizuj(self, rychlost):
        self.x -= rychlost

        if self.x < -VELIKOST_KAKTUSU[0]:
            self.obnov()

    def vykresli(self, obrazovka):
        obrazovka.blit(self.obrazek, (self.x, self.y))

    def kolize(self, hrac):
        return self.obrazek.get_rect(
            topleft=(self.x, self.y)
        ).colliderect(hrac.obdelnik)