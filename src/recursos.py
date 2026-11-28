
import pygame

from config import (
    RUTA_PANEL_HUD,
    RUTA_SPRITES,
    RUTA_FUENTE,
)


def cargar_panel_hud():
    """Carga el marco decorativo del HUD si el recurso está disponible."""
    if not RUTA_PANEL_HUD.is_file():
        print("Aviso: no se encontró el panel del HUD; se usará el marco simple.")
        return None

    try:
        # Se usa convert_alpha para mantener la transparencia del PNG de Kenney.
        return pygame.image.load(str(RUTA_PANEL_HUD)).convert_alpha()
    except (pygame.error, OSError) as error:
        print("Aviso: no se pudo cargar el panel del HUD; se usará el marco simple. {}".format(error))
        return None


def cargar_sprites():
    """Carga los sprites elegidos del pack; los que falten usan dibujos simples."""
    nombres = ("player", "enemy", "platform", "powerup")
    sprites = {}

    for nombre in nombres:
        ruta = RUTA_SPRITES / (nombre + ".png")
        try:
            sprites[nombre] = pygame.image.load(str(ruta)).convert_alpha()
        except (pygame.error, OSError) as error:
            sprites[nombre] = None
            print("Aviso: no se pudo cargar el sprite '{}': {}".format(nombre, error))

    return sprites


def cargar_fuentes():
    """Carga la fuente pixelada y usa la tipografía de Pygame como respaldo."""
    tamanos = (64, 30, 24)

    try:
        if RUTA_FUENTE.is_file():
            # Se reutiliza la misma familia tipográfica en títulos, textos y HUD
            # para mantener una apariencia pixelada coherente en todo el juego.
            return tuple(pygame.font.Font(str(RUTA_FUENTE), tamano) for tamano in tamanos)

        print("Aviso: no se encontró Kenney Pixel; se usará la fuente predeterminada.")
    except (pygame.error, OSError) as error:
        print("Aviso: no se pudo cargar Kenney Pixel; se usará la fuente predeterminada. {}".format(error))

    # El juego sigue siendo ejecutable aunque falte o esté dañada la fuente.
    return tuple(pygame.font.Font(None, tamano) for tamano in tamanos)
