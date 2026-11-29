
import pygame

from config import (
    RUTA_PANEL_HUD,
    RUTA_SPRITES,
    RUTA_SPRITES_CYBORG,
    RUTA_SPRITES_SPRITEPILOT,
    RUTA_SPRITES_MAGIC,
    RUTA_SPRITES_LIFE,
    RUTA_SPRITES_POTIONS,
    RUTA_SPRITES_WINGBOOTS,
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


def cargar_frames(ruta, cantidad_frames):
    """Carga un spritesheet y separa sus fotogramas individuales."""
    try:
        imagen = pygame.image.load(str(ruta)).convert_alpha()
    except (pygame.error, OSError) as error:
        print("Aviso: no se pudo cargar el spritesheet '{}': {}".format(ruta.name, error))
        return None

    ancho_frame = imagen.get_width() // cantidad_frames
    alto_frame = imagen.get_height()

    if imagen.get_width() % cantidad_frames != 0:
        print("Aviso: el ancho del spritesheet '{}' no es divisible por la cantidad de fotogramas.".format(ruta.name))
        return None

    frames = []

    for indice in range(cantidad_frames):
        # Recorto cada fotograma conservando su transparencia.
        rectangulo = pygame.Rect(indice * ancho_frame, 0, ancho_frame, alto_frame)
        frame = imagen.subsurface(rectangulo).copy()
        frames.append(frame)

    return frames


def escalar_frames(frames, tamano):
    """Prepara los fotogramas escalados para reutilizarlos durante el juego."""
    if frames is None:
        return None

    return [
        pygame.transform.scale(frame, tamano)
        for frame in frames
    ]


def cargar_sprites():
    """Carga y prepara los sprites para reutilizarlos durante la partida."""
    nombres = ("player", "enemy", "platform", "powerup")
    sprites = {}

    # Defino cuántos fotogramas tiene cada animación del personaje.
    animaciones = {
        "idle": ("cyber prisoner idle-Sheet.png", 8),
        "run": ("cyber prisoner run cycle-Sheet.png", 8),
        "jump": ("cyber prisoner jump cycle -Sheet.png", 11),
        "hurt": ("cyber prisoner hurt-Sheet.png", 3),
        "death": ("cyber prisoner death-Sheet.png", 6),
    }

    sprites["animaciones"] = {}

    # Cargo los nueve fotogramas de cada poción para reutilizarlos durante el juego.
    pociones = {
        "pocion_verde": "verde",
        "pocion_azul": "azul",
        "pocion_dorado": "dorado",
    }

    for nombre, carpeta in pociones.items():
        ruta = RUTA_SPRITES_POTIONS / carpeta
        frames = []

        for indice in range(9):
            archivo = ruta / "Small Vial - {} - {:04d}.png".format(
                {"verde": "GREEN", "azul": "BLUE", "dorado": "GOLD"}[carpeta],
                indice,
            )

            try:
                imagen = pygame.image.load(str(archivo)).convert_alpha()
                frames.append(pygame.transform.scale(imagen, (15, 26)))
            except (pygame.error, OSError) as error:
                print("Aviso: no se pudo cargar el fotograma '{}': {}".format(archivo.name, error))
                frames = []
                break

        if frames:
            sprites["animaciones"][nombre] = frames

    # Cargo los iconos de vida y tiempo para reutilizarlos durante la partida.
    sprites["vida"] = None
    sprites["tiempo"] = None

    iconos = {
        "vida": "heart_32.png",
        "tiempo": "hourglass_32.png",
    }

    for nombre, archivo in iconos.items():
        ruta = RUTA_SPRITES_LIFE / archivo

        try:
            imagen = pygame.image.load(str(ruta)).convert_alpha()
            sprites[nombre] = pygame.transform.scale(imagen, (24, 24))
        except (pygame.error, OSError) as error:
            print("Aviso: no se pudo cargar el icono '{}': {}".format(archivo, error))

    for nombre, (archivo, cantidad) in animaciones.items():
        ruta = RUTA_SPRITES_CYBORG / archivo
        frames = cargar_frames(ruta, cantidad)

        if frames is not None:
            # Ajusto los fotogramas al tamaño del personaje sin cambiar su proporción.
            frames = escalar_frames(frames, (44, 44))
            sprites["animaciones"][nombre] = frames

    # Preparo los fotogramas invertidos para reutilizarlos al mirar a la izquierda.
    for nombre, frames in list(sprites["animaciones"].items()):
        sprites["animaciones"][nombre + "_izquierda"] = [
            pygame.transform.flip(frame, True, False)
            for frame in frames
        ]

    # Cargo los ocho fotogramas del murciélago para los enemigos voladores.
    ruta_murcielago = RUTA_SPRITES_SPRITEPILOT / "bat-32px_strip8.png"
    frames_murcielago = cargar_frames(ruta_murcielago, 8)

    if frames_murcielago is not None:
        sprites["animaciones"]["bat"] = escalar_frames(
            frames_murcielago,
            (36, 36),
        )

    # Cargo los fotogramas de los efectos mágicos para reutilizarlos durante el juego.
    efectos_magicos = {
        "shield": ("shield-bubble-32px_strip12.png", 12),
        "portal": ("portal-32px_strip8.png", 8),
    }

    for nombre, (archivo, cantidad) in efectos_magicos.items():
        ruta = RUTA_SPRITES_MAGIC / archivo
        frames = cargar_frames(ruta, cantidad)

        if frames is not None:
            sprites["animaciones"][nombre] = escalar_frames(
                frames,
                (30, 30),
            )

    for nombre in nombres:
        ruta = RUTA_SPRITES / (nombre + ".png")
        try:
            sprites[nombre] = pygame.image.load(str(ruta)).convert_alpha()
        except (pygame.error, OSError) as error:
            sprites[nombre] = None
            print("Aviso: no se pudo cargar el sprite '{}': {}".format(nombre, error))

    # Preparo las variantes únicamente si se cargaron las imágenes originales.
    if sprites["player"] is not None:
        jugador = sprites["player"].copy()
        jugador.fill((255, 235, 190, 255), special_flags=pygame.BLEND_RGBA_MULT)
        jugador = pygame.transform.scale(jugador, (36, 36))

        sprites["player"] = jugador
        sprites["player_izquierda"] = pygame.transform.flip(jugador, True, False)
    else:
        sprites["player_izquierda"] = None

    if sprites["enemy"] is not None:
        enemigo = sprites["enemy"]
        sprites["enemy"] = {}

        for tamano in range(30, 39):
            variante = enemigo.copy()
            variante.fill((230, 155, 210, 255), special_flags=pygame.BLEND_RGBA_MULT)
            sprites["enemy"][tamano] = pygame.transform.scale(variante, (tamano, tamano))
    else:
        sprites["enemy"] = None

    if sprites["powerup"] is not None:
        colores = {
            "escudo": (90, 155, 240),
            "salto": (190, 110, 230),
            "vida": (230, 75, 105),
            "tiempo": (90, 215, 205),
            "teletransporte": (245, 170, 70),
        }
        imagen = sprites["powerup"]
        sprites["powerup"] = {}

        for tipo, color in colores.items():
            variante = imagen.copy()
            variante.fill((*color, 255), special_flags=pygame.BLEND_RGBA_MULT)
            sprites["powerup"][tipo] = pygame.transform.scale(variante, (30, 30))
    else:
        sprites["powerup"] = {}

    # Preparo las Wingboots para reemplazar el icono genérico de salto.
    ruta_wingboots = RUTA_SPRITES_WINGBOOTS / "spr_wingboots.gif"

    try:
        imagen_wingboots = pygame.image.load(str(ruta_wingboots))
        color_transparente = imagen_wingboots.get_colorkey()
        imagen_wingboots.set_colorkey(color_transparente)

        # Recorto el espacio transparente para aprovechar mejor el tamaño del sprite.
        area_visible = imagen_wingboots.get_bounding_rect()
        imagen_wingboots = imagen_wingboots.subsurface(area_visible).copy()

        # Amplío solamente el dibujo visible a 22x22 píxeles.
        imagen_wingboots = pygame.transform.scale(imagen_wingboots, (22, 22))
        imagen_wingboots.set_colorkey(color_transparente)

        sprites["powerup"]["salto"] = imagen_wingboots

    except (pygame.error, OSError) as error:
        print("Aviso: no se pudieron cargar las Wingboots: {}".format(error))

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
