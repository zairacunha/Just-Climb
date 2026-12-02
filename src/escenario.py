
import random
import pygame

from config import (
    ANCHO,
    ALTO,
    ANCHO_JUGADOR,
    ALTO_JUGADOR,
    ALTO_PLATAFORMA,
    ANCHO_PLATAFORMA,
    ALTURA_META,
    INDICE_PODER_VIDA_EXTRA,
    PROBABILIDAD_FRASCO,
    PROBABILIDAD_POWER_UP,
    SEPARACION_PLATAFORMA_MIN,
    SEPARACION_PLATAFORMA_MAX,
    DESPLAZAMIENTO_PLATAFORMA_MAX,
    INTERVALO_ENEMIGO_MIN,
    INTERVALO_ENEMIGO_MAX,
    INTERVALO_ESCOMBRO_MIN,
    INTERVALO_ESCOMBRO_MAX,
)


def crear_escenario():
    """Genera plataformas, frascos y poderes para una partida nueva."""
    plataformas = []
    frascos = []
    poderes = []

    # Plataforma inicial ancha: sirve como punto de partida seguro.
    plataforma_inicial = pygame.Rect(ANCHO // 2 - 90, 520, 180, ALTO_PLATAFORMA)
    plataformas.append(plataforma_inicial)

    # Se crean plataformas hacia arriba. En coordenadas del mundo, subir
    # significa que la coordenada Y se vuelve más pequeña.
    y = plataforma_inicial.y
    plataforma_anterior = plataforma_inicial
    cantidad_plataformas = int(ALTURA_META / SEPARACION_PLATAFORMA_MIN) + 25

    for indice in range(cantidad_plataformas):
        # La distancia vertical es menor que antes para que el salto sea más fácil.
        separacion = random.randint(
            SEPARACION_PLATAFORMA_MIN,
            SEPARACION_PLATAFORMA_MAX,
        )
        y -= separacion

        # En vez de elegir cualquier punto de la pantalla, limitamos el cambio
        # horizontal tomando como referencia la plataforma anterior. Así se
        # evita que aparezca una plataforma demasiado lejos para alcanzarla.
        centro_anterior = plataforma_anterior.centerx
        desplazamiento = random.randint(
            -DESPLAZAMIENTO_PLATAFORMA_MAX,
            DESPLAZAMIENTO_PLATAFORMA_MAX,
        )
        centro_nuevo = max(
            ANCHO_PLATAFORMA // 2 + 10,
            min(ANCHO - ANCHO_PLATAFORMA // 2 - 10,
                centro_anterior + desplazamiento),
        )
        x = centro_nuevo - ANCHO_PLATAFORMA // 2
        plataforma = pygame.Rect(x, y, ANCHO_PLATAFORMA, ALTO_PLATAFORMA)
        plataformas.append(plataforma)
        plataforma_anterior = plataforma

        # Algunas plataformas pueden tener un frasco o un power-up.
        if random.random() < PROBABILIDAD_FRASCO:
            tipo = random.choices(
                ["verde", "azul", "dorado"],
                weights=[70, 25, 5],
                k=1,
            )[0]

            frasco = {
                "rect": pygame.Rect(
                    x + random.randint(8, 70),
                    y - 34,
                    18,
                    30,
                ),
                "tipo": tipo,
            }
            frascos.append(frasco)

        # A Second Chance aparece como máximo una vez por partida.
        if indice == INDICE_PODER_VIDA_EXTRA:
            poderes.append({
                "rect": pygame.Rect(x + 42, y - 42, 30, 30),
                "tipo": "vida",
            })
        elif random.random() < PROBABILIDAD_POWER_UP:
            tipo = random.choice(["escudo", "salto", "tiempo", "teletransporte"])
            poderes.append({
                "rect": pygame.Rect(x + 42, y - 42, 30, 30),
                "tipo": tipo,
            })

    return plataformas, frascos, poderes


def nuevo_estado_partida():
    """Prepara las variables de una partida nueva."""
    jugador = pygame.Rect(ANCHO // 2 - ANCHO_JUGADOR // 2, 462,
                          ANCHO_JUGADOR, ALTO_JUGADOR)
    plataformas, frascos, poderes = crear_escenario()

    return {
        "jugador": jugador,
        "mirando_izquierda": False,
        "animacion": "idle",
        "animacion_inicio_ms": pygame.time.get_ticks(),
        "velocidad_y": 0.0,
        "en_plataforma": False,
        "plataformas": plataformas,
        "enemigos_caida": [],
        "proximo_enemigo_ms": (
            pygame.time.get_ticks()
            + random.randint(INTERVALO_ENEMIGO_MIN, INTERVALO_ENEMIGO_MAX)
        ),
        "escombros_caida": [],
        "proximo_escombro_ms": (
            pygame.time.get_ticks()
            + random.randint(INTERVALO_ESCOMBRO_MIN, INTERVALO_ESCOMBRO_MAX)
        ),
        "frascos": frascos,
        "poderes": poderes,
        "camara_y": 0.0,
        "altura_maxima": 0,
        "puntaje": 0,
        "vidas": 3,
        "invulnerable_hasta": 0,
        "escudo_hasta": 0,
        "salto_alto_hasta": 0,
        "tiempo_detenido_hasta": 0,
        "puede_controlar_tiempo": False,
        "puede_teletransportarse": False,
        "tiempo_ya_usado": False,
        "teletransporte_ya_usado": False,
        "pausa_inicio_ms": 0,
        "motivo_fin": "",
        "terminada": False,
        "victoria": False,
    }
