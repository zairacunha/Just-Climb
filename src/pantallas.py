
import pygame

import random

from config import (
    ANCHO,
    ALTO,
    ALTURA_META,
    ALTURA_POR_PISO,
    MAX_PISOS,
    COLOR_FONDO,
    COLOR_PANEL,
    COLOR_TEXTO,
    COLOR_SECUNDARIO,
    COLOR_PLATAFORMA,
    COLOR_JUGADOR,
    COLOR_FRASCO,
    COLOR_CIELO_SUPERIOR,
    COLOR_CIELO_INFERIOR,
    COLOR_NUBE_LEJANA,
    COLOR_NUBE_CERCANA,
    VELOCIDAD_NUBES_LEJANAS,
    VELOCIDAD_NUBES_CERCANAS,
    VELOCIDAD_HORIZONTAL_LEJANA,
    VELOCIDAD_HORIZONTAL_CERCANA,
)


def dibujar_texto(pantalla, fuente, texto, x, y, color=COLOR_TEXTO, centrado=False):
    """Dibuja texto en pantalla, con opción de centrarlo horizontalmente."""
    superficie = fuente.render(str(texto), True, color)
    if centrado:
        x -= superficie.get_width() // 2
    pantalla.blit(superficie, (x, y))
    return superficie.get_rect(topleft=(x, y))


def dibujar_sprite(pantalla, sprites, nombre, rectangulo, tinte=None):
    """Dibuja una variante ya preparada del sprite."""
    if not sprites:
        return False

    imagen = sprites.get(nombre)

    if imagen is None:
        return False

    # Busco la variante según el tamaño o el tipo del objeto.
    if nombre == "enemy":
        imagen = imagen.get(rectangulo.width)
    elif nombre == "powerup":
        imagen = imagen.get(tinte)

    if imagen is None:
        return False

    # Centro la imagen preparada dentro del rectángulo del objeto.
    destino = imagen.get_rect(center=rectangulo.center)
    pantalla.blit(imagen, destino.topleft)
    return True


def dibujar_animacion(pantalla, sprites, nombre, rectangulo, ahora, inicio, mirando_izquierda=False):
    """Dibuja el fotograma correspondiente de una animación."""
    animaciones = sprites.get("animaciones", {})

    sufijo = "_izquierda" if mirando_izquierda else ""
    frames = animaciones.get(nombre + sufijo)

    if not frames:
        return False

    # Cambio de fotograma cada 100 milisegundos.
    indice = ((ahora - inicio) // 100) % len(frames)
    imagen = frames[indice]

    destino = imagen.get_rect(center=rectangulo.center)
    pantalla.blit(imagen, destino.topleft)

    return True
def dibujar_plataforma_texturizada(pantalla, rectangulo, sprites):
    """Repite el tile de plataforma horizontalmente, sin estirar sus píxeles."""
    imagen = sprites.get("platform") if sprites else None
    if imagen is None:
        return False

    # El tile original es de 16x16; solo se adapta su alto al collider actual.
    tile = pygame.transform.scale(imagen, (16, rectangulo.height)).copy()
    tile.fill((190, 235, 205, 255), special_flags=pygame.BLEND_RGBA_MULT)

    for x in range(rectangulo.left, rectangulo.right, tile.get_width()):
        ancho_visible = min(tile.get_width(), rectangulo.right - x)
        segmento = tile.subsurface(pygame.Rect(0, 0, ancho_visible, tile.get_height()))
        pantalla.blit(segmento, (x, rectangulo.top))
    return True


def dibujar_boton(pantalla, fuente, rectangulo, texto, seleccionado=False):
    """Dibuja un botón simple que se puede usar con mouse o teclado."""
    color = (100, 74, 92) if seleccionado else COLOR_PANEL
    pygame.draw.rect(pantalla, color, rectangulo, border_radius=9)
    pygame.draw.rect(pantalla, (130, 134, 155), rectangulo, 2, border_radius=9)
    dibujar_texto(
        pantalla, fuente, texto,
        rectangulo.centerx, rectangulo.centery - fuente.get_height() // 2,
        COLOR_TEXTO, centrado=True,
    )


def dibujar_panel_hud(pantalla, rectangulo, textura):
    """Dibuja un panel con marco de Kenney sin estirar ni deformar sus esquinas."""
    # La base oscura mantiene el texto legible sobre cualquier parte del escenario.
    fondo = pygame.Surface(rectangulo.size, pygame.SRCALPHA)
    fondo.fill((12, 14, 24, 225))
    pantalla.blit(fondo, rectangulo.topleft)

    # Si el PNG falta, usamos un marco sencillo para que el HUD siga funcionando.
    if textura is None:
        pygame.draw.rect(pantalla, (70, 74, 92), rectangulo, 2, border_radius=8)
        return

    # El PNG elegido mide 48x48. Se divide en nueve partes para conservar las
    # esquinas y escalar únicamente los bordes y el centro al tamaño del HUD.
    tamano_esquina = 12
    ancho_textura, alto_textura = textura.get_size()
    tamano_esquina = min(tamano_esquina, ancho_textura // 3, alto_textura // 3)

    ancho_centro = ancho_textura - tamano_esquina * 2
    alto_centro = alto_textura - tamano_esquina * 2
    ancho_destino_centro = max(1, rectangulo.width - tamano_esquina * 2)
    alto_destino_centro = max(1, rectangulo.height - tamano_esquina * 2)

    # Cada par indica la zona de origen y su posición/tamaño de destino.
    partes = [
        ((0, 0, tamano_esquina, tamano_esquina),
         (rectangulo.left, rectangulo.top, tamano_esquina, tamano_esquina)),
        ((tamano_esquina, 0, ancho_centro, tamano_esquina),
         (rectangulo.left + tamano_esquina, rectangulo.top,
          ancho_destino_centro, tamano_esquina)),
        ((ancho_textura - tamano_esquina, 0, tamano_esquina, tamano_esquina),
         (rectangulo.right - tamano_esquina, rectangulo.top,
          tamano_esquina, tamano_esquina)),
        ((0, tamano_esquina, tamano_esquina, alto_centro),
         (rectangulo.left, rectangulo.top + tamano_esquina,
          tamano_esquina, alto_destino_centro)),
        ((tamano_esquina, tamano_esquina, ancho_centro, alto_centro),
         (rectangulo.left + tamano_esquina, rectangulo.top + tamano_esquina,
          ancho_destino_centro, alto_destino_centro)),
        ((ancho_textura - tamano_esquina, tamano_esquina,
          tamano_esquina, alto_centro),
         (rectangulo.right - tamano_esquina, rectangulo.top + tamano_esquina,
          tamano_esquina, alto_destino_centro)),
        ((0, alto_textura - tamano_esquina, tamano_esquina, tamano_esquina),
         (rectangulo.left, rectangulo.bottom - tamano_esquina,
          tamano_esquina, tamano_esquina)),
        ((tamano_esquina, alto_textura - tamano_esquina,
          ancho_centro, tamano_esquina),
         (rectangulo.left + tamano_esquina, rectangulo.bottom - tamano_esquina,
          ancho_destino_centro, tamano_esquina)),
        ((ancho_textura - tamano_esquina, alto_textura - tamano_esquina,
          tamano_esquina, tamano_esquina),
         (rectangulo.right - tamano_esquina, rectangulo.bottom - tamano_esquina,
          tamano_esquina, tamano_esquina)),
    ]

    for origen, destino in partes:
        recorte = textura.subsurface(pygame.Rect(origen)).copy()
        # El PNG original es blanco; se tiñe a borgoña para armonizar con el horror.
        recorte.fill((190, 120, 145, 255), special_flags=pygame.BLEND_RGBA_MULT)
        recorte = pygame.transform.scale(recorte, (destino[2], destino[3]))
        # Un toque de transparencia suaviza el blanco del marco para la estética oscura.
        recorte.set_alpha(210)
        pantalla.blit(recorte, (destino[0], destino[1]))

def crear_cielo():
    """Crea una superficie con un degradado vertical para el fondo."""
    cielo = pygame.Surface((ANCHO, ALTO))

    for y in range(ALTO):
        proporcion = y / ALTO

        rojo = int(
            COLOR_CIELO_SUPERIOR[0] +
            (COLOR_CIELO_INFERIOR[0] - COLOR_CIELO_SUPERIOR[0]) * proporcion
        )
        verde = int(
            COLOR_CIELO_SUPERIOR[1] +
            (COLOR_CIELO_INFERIOR[1] - COLOR_CIELO_SUPERIOR[1]) * proporcion
        )
        azul = int(
            COLOR_CIELO_SUPERIOR[2] +
            (COLOR_CIELO_INFERIOR[2] - COLOR_CIELO_SUPERIOR[2]) * proporcion
        )

        pygame.draw.line(cielo, (rojo, verde, azul), (0, y), (ANCHO, y))

    return cielo


def crear_nube(ancho, alto, color):
    """Genera una nube con varias elipses superpuestas."""
    nube = pygame.Surface((ancho, alto), pygame.SRCALPHA)

    pygame.draw.ellipse(
        nube,
        color,
        (ancho * 0.15, alto * 0.35, ancho * 0.45, alto * 0.55)
    )
    pygame.draw.ellipse(
        nube,
        color,
        (ancho * 0.35, alto * 0.10, ancho * 0.40, alto * 0.75)
    )
    pygame.draw.ellipse(
        nube,
        color,
        (ancho * 0.55, alto * 0.35, ancho * 0.35, alto * 0.55)
    )

    return nube


def crear_capa_nubes(cantidad, color, ancho_min, ancho_max, alto_min, alto_max):
    """Crea una lista de nubes con posiciones y tamaños aleatorios."""

    nubes = []

    for _ in range(cantidad):
        ancho = random.randint(ancho_min, ancho_max)
        alto = random.randint(alto_min, alto_max)

        nube = crear_nube(ancho, alto, color)

        x = random.randint(-ancho, ANCHO)
        y = random.randint(0, ALTO)

        nubes.append((nube, x, y))

    return nubes


def crear_fondos_parallax():
    """Prepara el cielo y las dos capas de nubes del fondo."""
    cielo = crear_cielo()

    nubes_lejanas = crear_capa_nubes(
        8, COLOR_NUBE_LEJANA,
        90, 150,
        25, 45
    )

    nubes_cercanas = crear_capa_nubes(
        6, COLOR_NUBE_CERCANA,
        140, 230,
        45, 75
    )

    return cielo, nubes_lejanas, nubes_cercanas


def dibujar_capa_nubes(pantalla, nubes, camara_y, velocidad,
                       velocidad_horizontal, tiempo_ms):
    """Dibuja una capa de nubes con movimiento parallax vertical y horizontal."""
    for nube, x, y in nubes:
        ancho = nube.get_width()
        alto = nube.get_height()

        # Calculo el desplazamiento vertical según la cámara.
        y_pantalla = int((y - camara_y * velocidad) % (ALTO + alto)) - alto

        # Calculo el desplazamiento horizontal según el tiempo transcurrido.
        desplazamiento_x = (
            tiempo_ms / 1000 * velocidad_horizontal
        ) % (ANCHO + ancho)

        x_pantalla = int((x - desplazamiento_x) % (ANCHO + ancho)) - ancho

        # Dibujo la nube y sus copias para evitar cortes en los bordes.
        pantalla.blit(nube, (x_pantalla, y_pantalla))
        pantalla.blit(nube, (x_pantalla + ANCHO + ancho, y_pantalla))
        pantalla.blit(nube, (x_pantalla, y_pantalla + ALTO + alto))
        pantalla.blit(
            nube,
            (x_pantalla + ANCHO + ancho, y_pantalla + ALTO + alto)
        )


def dibujar_fondo(pantalla, fondos, camara_y=0):
    """Dibuja el cielo y las capas de nubes con efecto parallax."""
    cielo, nubes_lejanas, nubes_cercanas = fondos

    # Obtengo el tiempo para mantener el movimiento continuo.
    tiempo_ms = pygame.time.get_ticks()

    pantalla.blit(cielo, (0, 0))

    dibujar_capa_nubes(
        pantalla,
        nubes_lejanas,
        camara_y,
        VELOCIDAD_NUBES_LEJANAS,
        VELOCIDAD_HORIZONTAL_LEJANA,
        tiempo_ms
    )

    dibujar_capa_nubes(
        pantalla,
        nubes_cercanas,
        camara_y,
        VELOCIDAD_NUBES_CERCANAS,
        VELOCIDAD_HORIZONTAL_CERCANA,
        tiempo_ms
    )



def dibujar_menu(pantalla, fuentes, seleccion, fondos):
    """Muestra el menú principal."""
    dibujar_fondo(pantalla, fondos)
    fuente_titulo, fuente, _ = fuentes
    dibujar_texto(pantalla, fuente_titulo, "JUST CLIMB", ANCHO // 2, 115,
                  (220, 90, 105), centrado=True)
    dibujar_texto(pantalla, fuente, "Escapa del edificio abandonado",
                  ANCHO // 2, 185, COLOR_SECUNDARIO, centrado=True)

    opciones = [
        "ESCAPE - Jugar",
        "SCORE - Ranking",
        "HELP - Ayuda",
        "GIVE UP - Salir",
    ]
    botones = []
    for indice, opcion in enumerate(opciones):
        rectangulo = pygame.Rect(ANCHO // 2 - 150, 235 + indice * 68, 300, 50)
        dibujar_boton(pantalla, fuente, rectangulo, opcion, indice == seleccion)
        botones.append(rectangulo)

    dibujar_texto(pantalla, fuente, "Flechas para elegir · Enter para confirmar",
                  ANCHO // 2, 535, COLOR_SECUNDARIO, centrado=True)
    return botones


def dibujar_ayuda(pantalla, fuentes, fondos):
    """Muestra los controles y explica brevemente las reglas."""
    dibujar_fondo(pantalla, fondos)
    fuente_titulo, fuente, fuente_pequena = fuentes
    dibujar_texto(pantalla, fuente_titulo, "AYUDA", ANCHO // 2, 55,
                  (220, 90, 105), centrado=True)

    lineas = [
        "Flecha izquierda / derecha: moverte por el escenario.",
        "Barra espaciadora: saltar cuando estás sobre una plataforma.",
        "R: activar Control del tiempo si ya lo recogiste.",
        "T: usar Teletransporte si ya lo recogiste.",
        "",
        "Aterriza sobre plataformas y asciende hasta la meta.",
        "Esquiva las criaturas; cada golpe resta una vida.",
        "Recoge frascos para sumar puntos.",
        "Escudo: 10 segundos. Super Bunny Jump: 5 minutos.",
        "A Second Chance: suma una vida. La caída termina la partida.",
        "Control del tiempo y Teletransporte se usan una vez.",
        "",
        "F11: pantalla completa.  ESC o ENTER: volver al menú.",
    ]
    for indice, linea in enumerate(lineas):
        dibujar_texto(pantalla, fuente_pequena, linea, ANCHO // 2, 145 + indice * 30,
                      COLOR_TEXTO, centrado=True)


def dibujar_partida(pantalla, fuentes, estado, ahora, textura_hud=None, sprites=None, fondos=None):
    """Dibuja el escenario, el personaje y el HUD."""
    fuente_titulo, fuente, fuente_pequena = fuentes
    camara_y = estado["camara_y"]

    dibujar_fondo(pantalla, fondos, camara_y)
    # Solo dibujamos objetos cercanos a la pantalla para evitar trabajo inútil.
    for plataforma in estado["plataformas"]:
        y_pantalla = plataforma.y - camara_y
        if -40 <= y_pantalla <= ALTO + 40:
            rect = pygame.Rect(plataforma.x, int(y_pantalla), plataforma.w, plataforma.h)
            if not dibujar_plataforma_texturizada(pantalla, rect, sprites):
                pygame.draw.rect(pantalla, COLOR_PLATAFORMA, rect, border_radius=5)
                pygame.draw.rect(pantalla, (44, 98, 78), rect, 2, border_radius=5)

    for frasco in estado["frascos"]:
        rect_original = frasco["rect"]
        y_pantalla = rect_original.y - camara_y

        if -40 <= y_pantalla <= ALTO + 40:
            rect = pygame.Rect(
                rect_original.x,
                int(y_pantalla),
                rect_original.w,
                rect_original.h,
            )

            # Dibujo la animación correspondiente al color del frasco.
            nombre = "pocion_" + frasco["tipo"]

            if not dibujar_animacion(
                pantalla,
                sprites,
                nombre,
                rect,
                ahora,
                0,
            ):
                # Mantengo un dibujo provisional si no se pudo cargar el sprite.
                pygame.draw.rect(pantalla, COLOR_FRASCO, rect, border_radius=4)
                pygame.draw.rect(
                    pantalla,
                    (200, 250, 255),
                    (rect.x + 5, rect.y + 4, 4, 14),
                )

    # Los monstruos que caen se dibujan como criaturas violetas con ojos rojos.
    # Su posición se guarda en coordenadas del mundo y se convierte a pantalla.
    for enemigo in estado["enemigos_caida"]:
        rect_original = enemigo["rect"]
        y_pantalla = rect_original.y - camara_y
        if -45 <= y_pantalla <= ALTO + 45:
            rect = pygame.Rect(
                rect_original.x,
                int(y_pantalla),
                rect_original.w,
                rect_original.h,
            )
            if not dibujar_animacion(
                pantalla,
                sprites,
                "bat",
                rect,
                ahora,
                enemigo["animacion_inicio_ms"],
            ) and not dibujar_sprite(pantalla, sprites, "enemy", rect):
                pygame.draw.ellipse(pantalla, (150, 75, 175), rect)
                pygame.draw.ellipse(pantalla, (70, 35, 90), rect, 2)
                pygame.draw.circle(
                    pantalla,
                    (245, 80, 100),
                    (rect.centerx - 6, rect.centery - 3),
                    3,
                )
                pygame.draw.circle(
                    pantalla,
                    (245, 80, 100),
                    (rect.centerx + 6, rect.centery - 3),
                    3,
                )

    # Dibujo los escombros como rocas grises para distinguirlos de los monstruos.
    for escombro in estado["escombros_caida"]:
        rect_original = escombro["rect"]
        y_pantalla = rect_original.y - camara_y
        if -45 <= y_pantalla <= ALTO + 45:
            rect = pygame.Rect(
                rect_original.x,
                int(y_pantalla),
                rect_original.w,
                rect_original.h,
            )
            puntos = [
                (rect.left + rect.width // 4, rect.top),
                (rect.right - rect.width // 5, rect.top + rect.height // 6),
                (rect.right, rect.top + rect.height * 2 // 3),
                (rect.centerx + rect.width // 5, rect.bottom),
                (rect.left + rect.width // 6, rect.bottom - rect.height // 8),
                (rect.left, rect.top + rect.height // 2),
            ]
            pygame.draw.polygon(pantalla, (115, 115, 125), puntos)
            pygame.draw.polygon(pantalla, (55, 55, 65), puntos, 2)
            pygame.draw.line(
                pantalla,
                (75, 75, 85),
                (rect.left + rect.width // 3, rect.top + rect.height // 3),
                (rect.centerx, rect.centery),
                2,
            )

    colores_poder = {
        "escudo": (90, 155, 240),
        "salto": (190, 110, 230),
        "vida": (230, 75, 105),
        "tiempo": (90, 215, 205),
        "teletransporte": (245, 170, 70),
    }
    letras_poder = {"escudo": "E", "salto": "S", "vida": "+", "tiempo": "R", "teletransporte": "T"}
    for poder in estado["poderes"]:
        rect_original = poder["rect"]
        y_pantalla = rect_original.y - camara_y
        if -40 <= y_pantalla <= ALTO + 40:
            rect = pygame.Rect(rect_original.x, int(y_pantalla), rect_original.w, rect_original.h)
            icono_poder = {
                "vida": "vida",
                "tiempo": "tiempo",
            }.get(poder["tipo"])

            if icono_poder and sprites and sprites.get(icono_poder):
                imagen = sprites[icono_poder]
                destino = imagen.get_rect(center=rect.center)
                pantalla.blit(imagen, destino.topleft)
                continue

            animacion_poder = {
                "escudo": "shield",
                "teletransporte": "portal",
            }.get(poder["tipo"])

            if animacion_poder and dibujar_animacion(
                pantalla, sprites, animacion_poder, rect, ahora, 0
            ):
                dibujar_texto(pantalla, fuente_pequena, letras_poder[poder["tipo"]],
                              rect.centerx, rect.centery - fuente_pequena.get_height() // 2,
                              COLOR_TEXTO, centrado=True)
            elif dibujar_sprite(pantalla, sprites, "powerup", rect, poder["tipo"]):
                dibujar_texto(pantalla, fuente_pequena, letras_poder[poder["tipo"]],
                              rect.centerx, rect.centery - fuente_pequena.get_height() // 2,
                              COLOR_TEXTO, centrado=True)
            else:
                pygame.draw.rect(pantalla, colores_poder[poder["tipo"]], rect, border_radius=8)
                dibujar_texto(pantalla, fuente_pequena, letras_poder[poder["tipo"]],
                              rect.centerx, rect.centery - fuente_pequena.get_height() // 2,
                              COLOR_TEXTO, centrado=True)

    jugador = estado["jugador"]
    jugador_pantalla = pygame.Rect(jugador.x, int(jugador.y - camara_y), jugador.w, jugador.h)
    protegido = ahora < estado["escudo_hasta"] or ahora < estado["invulnerable_hasta"]

    # Alternar el parpadeo al recibir daño; así se nota la invulnerabilidad.
    mostrar_jugador = not (protegido and (ahora // 100) % 2 == 0)
    if mostrar_jugador:
        # Dibujo la animación correspondiente al estado actual del personaje.
        nombre_animacion = estado["animacion"]

        if not dibujar_animacion(
            pantalla,
            sprites,
            nombre_animacion,
            jugador_pantalla,
            ahora,
            estado["animacion_inicio_ms"],
            estado["mirando_izquierda"],
        ) and not dibujar_sprite(
            pantalla,
            sprites,
            "player_izquierda" if estado["mirando_izquierda"] else "player",
            jugador_pantalla,
        ):
            pygame.draw.rect(pantalla, COLOR_JUGADOR, jugador_pantalla, border_radius=8)
            pygame.draw.rect(pantalla, (75, 52, 40), jugador_pantalla, 2, border_radius=8)
            pygame.draw.circle(pantalla, (35, 35, 45),
                               (jugador_pantalla.centerx - 7, jugador_pantalla.y + 14), 3)
            pygame.draw.circle(pantalla, (35, 35, 45),
                               (jugador_pantalla.centerx + 7, jugador_pantalla.y + 14), 3)

    # El indicador nunca muestra un piso superior al máximo del juego.
    piso = min(MAX_PISOS, int(estado["altura_maxima"] / ALTURA_POR_PISO))
    hud = pygame.Rect(12, 12, 300, 106)
    dibujar_panel_hud(pantalla, hud, textura_hud)
    dibujar_texto(pantalla, fuente_pequena, "Puntos: {}".format(estado["puntaje"]), 25, 22)
    dibujar_texto(pantalla, fuente_pequena, "Vidas: {}".format(estado["vidas"]), 25, 48)
    dibujar_texto(pantalla, fuente_pequena, "Piso: {}".format(piso), 25, 74)

    if ahora < estado["escudo_hasta"]:
        texto_poder = "Escudo activo"
    elif ahora < estado["salto_alto_hasta"]:
        texto_poder = "Super Bunny Jump activo"
    elif estado["puede_controlar_tiempo"]:
        texto_poder = "R: Control del tiempo"
    elif estado["puede_teletransportarse"]:
        texto_poder = "T: Teletransporte"
    else:
        texto_poder = ""
    if texto_poder:
        # Alinear el estado de poder al margen derecho.
        superficie = fuente_pequena.render(texto_poder, True, COLOR_TEXTO)
        pantalla.blit(superficie, (ANCHO - superficie.get_width() - 18, 18))

    # Indicador vertical sencillo de progreso hacia la altura objetivo.
    barra = pygame.Rect(ANCHO - 26, 80, 12, 220)
    pygame.draw.rect(pantalla, (45, 48, 64), barra, border_radius=5)
    progreso = min(1.0, estado["altura_maxima"] / float(ALTURA_META))
    alto_progreso = int(barra.h * progreso)
    if alto_progreso > 0:
        relleno = pygame.Rect(barra.x, barra.bottom - alto_progreso, barra.w, alto_progreso)
        pygame.draw.rect(pantalla, (205, 80, 105), relleno, border_radius=5)

    if ahora < estado["tiempo_detenido_hasta"]:
        dibujar_texto(pantalla, fuente, "TIEMPO DETENIDO", ANCHO // 2, 35,
                      (110, 230, 220), centrado=True)

def dibujar_pausa(pantalla, fuentes, estado, ahora, textura_hud=None, sprites=None, fondos=None):
    """Dibuja la partida congelada y muestra el aviso de pausa."""
    dibujar_partida(pantalla, fuentes, estado, ahora, textura_hud, sprites, fondos)

    # Oscurezco ligeramente la pantalla para destacar el aviso.
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    capa.fill((0, 0, 0, 150))
    pantalla.blit(capa, (0, 0))

    fuente_titulo = fuentes[0]
    dibujar_texto(pantalla, fuente_titulo, "PAUSA",
                  ANCHO // 2, ALTO // 2 - 25,
                  COLOR_TEXTO, centrado=True)
    dibujar_texto(pantalla, fuentes[2], "P o ESC: continuar",
                  ANCHO // 2, ALTO // 2 + 35,
                  COLOR_SECUNDARIO, centrado=True)


def dibujar_fin(pantalla, fuentes, estado, ranking, nombre, ingresando_nombre=False, fondos=None):
    """Muestra el resultado y una lista del ranking."""
    dibujar_fondo(pantalla, fondos)
    fuente_titulo, fuente, fuente_pequena = fuentes
    titulo = "¡ESCAPASTE!" if estado["victoria"] else "GAME OVER"
    color_titulo = (110, 220, 155) if estado["victoria"] else (230, 90, 105)
    dibujar_texto(pantalla, fuente_titulo, titulo, ANCHO // 2, 35,
                  color_titulo, centrado=True)
    dibujar_texto(pantalla, fuente, estado["motivo_fin"], ANCHO // 2, 95,
                  COLOR_TEXTO, centrado=True)
    piso_final = min(MAX_PISOS, int(estado["altura_maxima"] / ALTURA_POR_PISO))
    dibujar_texto(pantalla, fuente, "Puntaje: {}   Piso: {}".format(
        estado["puntaje"], piso_final),
        ANCHO // 2, 135, COLOR_TEXTO, centrado=True)

    if ingresando_nombre:
        dibujar_texto(pantalla, fuente, "Escribe tu nombre y pulsa ENTER:",
                      ANCHO // 2, 205, COLOR_SECUNDARIO, centrado=True)
        dibujar_texto(pantalla, fuente_titulo, nombre if nombre else "_",
                      ANCHO // 2, 248, (245, 190, 90), centrado=True)
        return

    dibujar_texto(pantalla, fuente, "MEJORES 5", ANCHO // 2, 202,
                  (220, 90, 105), centrado=True)
    for indice, fila in enumerate(ranking[:5]):
        nombre_ranking, puntaje, fecha, piso = fila
        linea = "{}. {}  |  {} pts  |  piso {}".format(indice + 1, nombre_ranking, puntaje, piso)
        dibujar_texto(pantalla, fuente_pequena, linea, ANCHO // 2, 246 + indice * 29,
                      COLOR_TEXTO, centrado=True)

    opciones = "R: volver a jugar    M: menú" if estado["victoria"] else "R: continuar    M: menú"
    dibujar_texto(pantalla, fuente_pequena, opciones,
                  ANCHO // 2, 430, COLOR_SECUNDARIO, centrado=True)


def dibujar_ranking(pantalla, fuentes, ranking, fondos=None):
    """Muestra los cinco mejores resultados guardados."""
    dibujar_fondo(pantalla, fondos)
    fuente_titulo, fuente, fuente_pequena = fuentes

    dibujar_texto(pantalla, fuente_titulo, "RANKING",
                  ANCHO // 2, 65, (220, 90, 105), centrado=True)

    dibujar_texto(pantalla, fuente, "MEJORES 5 JUGADORES",
                  ANCHO // 2, 155, COLOR_SECUNDARIO, centrado=True)

    if not ranking:
        dibujar_texto(pantalla, fuente, "Todavía no hay puntuaciones.",
                      ANCHO // 2, 245, COLOR_TEXTO, centrado=True)
    else:
        for indice, fila in enumerate(ranking[:5]):
            nombre, puntaje, fecha, piso = fila
            linea = "{}. {}  |  {} pts  |  piso {}".format(
                indice + 1, nombre, puntaje, piso
            )
            dibujar_texto(
                pantalla, fuente_pequena, linea,
                ANCHO // 2, 215 + indice * 45,
                COLOR_TEXTO, centrado=True
            )

    dibujar_texto(pantalla, fuente_pequena,
                  "ENTER o ESC: volver al menú",
                  ANCHO // 2, 510, COLOR_SECUNDARIO, centrado=True)
