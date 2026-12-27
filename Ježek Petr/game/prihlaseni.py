import pygame
import bcrypt

from .nastaveni import SIRKA, VYSKA
from src.db import najdi_uzivatele


def prihlaseni(obrazovka, font):
    """Zobrazi prihlasovaci obrazovku hrace."""

    jmeno = ""
    heslo = ""
    aktivni_pole = "jmeno"
    chyba = ""

    # Vstupni pole a tlacitko
    pole_jmeno = pygame.Rect(300, 100, 300, 40)
    pole_heslo = pygame.Rect(300, 180, 300, 40)
    tlacitko = pygame.Rect(300, 250, 300, 45)

    hodiny = pygame.time.Clock()

    # Hlavni smycka prihlasovaci obrazovky
    while True:
        hodiny.tick(60)

        # Zpracovani udalosti
        for udalost in pygame.event.get():

            if udalost.type == pygame.QUIT:
                return None

            # Ovladani mysi
            if udalost.type == pygame.MOUSEBUTTONDOWN:
                if pole_jmeno.collidepoint(udalost.pos):
                    aktivni_pole = "jmeno"

                elif pole_heslo.collidepoint(udalost.pos):
                    aktivni_pole = "heslo"

                # Overeni prihlasovacich udaju
                elif tlacitko.collidepoint(udalost.pos):
                    uzivatel = najdi_uzivatele(jmeno)

                    if uzivatel is not None:
                        try:
                            platne_heslo = bcrypt.checkpw(
                                heslo.encode("utf-8"),
                                uzivatel["heslo"].encode("utf-8")
                            )
                        except ValueError:
                            platne_heslo = False

                        if platne_heslo:
                            return uzivatel["id"]

                    chyba = "Nespravne jmeno nebo heslo"

            # Ovladani klavesnici
            if udalost.type == pygame.KEYDOWN:

                if udalost.key == pygame.K_TAB:
                    if aktivni_pole == "jmeno":
                        aktivni_pole = "heslo"
                    else:
                        aktivni_pole = "jmeno"

                elif udalost.key == pygame.K_BACKSPACE:
                    if aktivni_pole == "jmeno":
                        jmeno = jmeno[:-1]
                    else:
                        heslo = heslo[:-1]

                elif udalost.unicode.isprintable():
                    if aktivni_pole == "jmeno":
                        jmeno += udalost.unicode
                    else:
                        heslo += udalost.unicode

        # Vykresleni prihlasovaci obrazovky
        obrazovka.fill((230, 220, 190))

        nadpis = font.render("PRIHLASENI", True, (40, 40, 40))
        obrazovka.blit(nadpis, (350, 20))

        # Vykresleni vstupnich poli a tlacitka
        pygame.draw.rect(obrazovka, (255, 255, 255), pole_jmeno)
        pygame.draw.rect(obrazovka, (255, 255, 255), pole_heslo)
        pygame.draw.rect(obrazovka, (60, 110, 60), tlacitko)

        # Zvyrazneni aktivniho pole
        if aktivni_pole == "jmeno":
            pygame.draw.rect(obrazovka, (60, 110, 60), pole_jmeno, 2)
        else:
            pygame.draw.rect(obrazovka, (60, 110, 60), pole_heslo, 2)

        # Popisky vstupnich poli
        obrazovka.blit(
            font.render("Uzivatelske jmeno", True, (40, 40, 40)),
            (300, 65)
        )

        obrazovka.blit(
            font.render("Heslo", True, (40, 40, 40)),
            (300, 145)
        )

        # Zobrazeni zadanych udaju
        obrazovka.blit(
            font.render(jmeno, True, (0, 0, 0)),
            (310, 105)
        )

        obrazovka.blit(
            font.render("*" * len(heslo), True, (0, 0, 0)),
            (310, 185)
        )

        # Text prihlasovaciho tlacitka
        text = font.render("PRIHLASIT SE", True, (255, 255, 255))
        obrazovka.blit(text, text.get_rect(center=tlacitko.center))

        # Zobrazeni chybove hlasky
        if chyba:
            text_chyby = font.render(chyba, True, (180, 30, 30))
            obrazovka.blit(
                text_chyby,
                text_chyby.get_rect(center=(450, 340))
            )

        # Aktualizace obrazovky
        pygame.display.flip()