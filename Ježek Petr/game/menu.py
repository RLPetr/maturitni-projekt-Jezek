import pygame


def zobraz_menu(obrazovka, font):
    obrazovka.fill((230, 220, 190))

    nadpis = font.render("DINO RUN", True, (40, 40, 40))
    start = font.render("STISKNI MEZERNIK PRO START", True, (40, 40, 40))

    obrazovka.blit(nadpis, (obrazovka.get_width() // 2 - nadpis.get_width() // 2, 180))
    obrazovka.blit(start, (obrazovka.get_width() // 2 - start.get_width() // 2, 280))


def zobraz_game_over(obrazovka, font, skore):
    obrazovka.fill((230, 220, 190))

    konec = font.render("GAME OVER", True, (180, 30, 30))
    vysledek = font.render(f"SKORE: {skore}", True, (40, 40, 40))
    restart = font.render("STISKNI R PRO RESTART", True, (40, 40, 40))

    obrazovka.blit(konec, (obrazovka.get_width() // 2 - konec.get_width() // 2, 150))
    obrazovka.blit(vysledek, (obrazovka.get_width() // 2 - vysledek.get_width() // 2, 230))
    obrazovka.blit(restart, (obrazovka.get_width() // 2 - restart.get_width() // 2, 310))