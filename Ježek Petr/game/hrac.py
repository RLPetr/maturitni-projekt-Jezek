
import pygame
import os

from .nastaveni import (
    VYSKA, CESTA_OBRAZKY,
    OBRAZKY_DINOSAURA, VELIKOST_DINOSAURA,
    RYCHLOST_ANIMACE, VYSKA_ZEME
)


class Hrac:
    def __init__(self):
        self.obrazky = []

        for soubor in OBRAZKY_DINOSAURA:
            cesta = os.path.join(CESTA_OBRAZKY, soubor)
            obrazek = pygame.image.load(cesta).convert_alpha()
            obrazek = pygame.transform.scale(obrazek, VELIKOST_DINOSAURA)
            self.obrazky.append(obrazek)

        self.x = 100
        self.y = VYSKA - VYSKA_ZEME - VELIKOST_DINOSAURA[1]
        self.obrazek_index = 0
        self.cas_animace = 0

        self.rychlost_skoku = 0
        self.gravitace = 0.8
        self.skace = False

        self.obdelnik = pygame.Rect(
            self.x, self.y,
            VELIKOST_DINOSAURA[0],
            VELIKOST_DINOSAURA[1]
        )

    def skok(self):
        if not self.skace:
            self.rychlost_skoku = -15
            self.skace = True

    def aktualizuj(self, cas):
        if not self.skace:
            self.cas_animace += cas

            if self.cas_animace >= RYCHLOST_ANIMACE:
                self.obrazek_index = (self.obrazek_index + 1) % len(self.obrazky)
                self.cas_animace = 0

        else:
            self.y += self.rychlost_skoku
            self.rychlost_skoku += self.gravitace

            if self.y >= VYSKA - VYSKA_ZEME - VELIKOST_DINOSAURA[1]:
                self.y = VYSKA - VYSKA_ZEME - VELIKOST_DINOSAURA[1]
                self.skace = False
                self.rychlost_skoku = 0

        self.obdelnik.topleft = (self.x, self.y)

    def vykresli(self, obrazovka):
        obrazek = self.obrazky[self.obrazek_index]
        obrazovka.blit(obrazek, (self.x, self.y))