
import random
import pygame

from audio import reproducir_efecto

from config import (
    ANCHO,
    ALTO,
    GRAVEDAD,
    FUERZA_SALTO,
    VELOCIDAD_HORIZONTAL,
    ALTURA_META,
    DURACION_ESCUDO,
    DURACION_SALTO_ALTO,
    DURACION_TIEMPO_DETENIDO,
    DURACION_INVULNERABILIDAD,
    MULTIPLICADOR_SUPER_SALTO,
    PUNTOS_FRASCO_AZUL,
    VELOCIDAD_ENEMIGO_MIN,
    VELOCIDAD_ENEMIGO_MAX,
    INTERVALO_ENEMIGO_MIN,
    INTERVALO_ENEMIGO_MAX,
    ALTURA_POR_PISO,
    PISOS_POR_NIVEL_DIFICULTAD,
    REDUCCION_INTERVALO_POR_NIVEL,
    INTERVALO_ENEMIGO_MIN_LIMITE,
    INTERVALO_ENEMIGO_MAX_LIMITE,
    AUMENTO_VELOCIDAD_POR_NIVEL,
    VELOCIDAD_ENEMIGO_MIN_LIMITE,
    VELOCIDAD_ENEMIGO_MAX_LIMITE,
    INTERVALO_ESCOMBRO_MIN,
    INTERVALO_ESCOMBRO_MAX,
    VELOCIDAD_ESCOMBRO_MIN,
    VELOCIDAD_ESCOMBRO_MAX,
)


def calcular_dificultad(estado):
    """Calcula el nivel de dificultad según los pisos alcanzados."""
    piso_actual = int(estado["altura_maxima"] / ALTURA_POR_PISO)
    nivel_dificultad = piso_actual // PISOS_POR_NIVEL_DIFICULTAD

    reduccion_intervalo = nivel_dificultad * REDUCCION_INTERVALO_POR_NIVEL
    aumento_velocidad = nivel_dificultad * AUMENTO_VELOCIDAD_POR_NIVEL

    intervalo_min = min(
        INTERVALO_ENEMIGO_MIN,
        max(
            INTERVALO_ENEMIGO_MIN_LIMITE,
            INTERVALO_ENEMIGO_MIN - reduccion_intervalo,
        ),
    )
    intervalo_max = min(
        INTERVALO_ENEMIGO_MAX,
        max(
            INTERVALO_ENEMIGO_MAX_LIMITE,
            INTERVALO_ENEMIGO_MAX - reduccion_intervalo,
        ),
    )

    velocidad_min = min(
        VELOCIDAD_ENEMIGO_MIN_LIMITE,
        VELOCIDAD_ENEMIGO_MIN + aumento_velocidad,
    )
    velocidad_max = min(
        VELOCIDAD_ENEMIGO_MAX_LIMITE,
        VELOCIDAD_ENEMIGO_MAX + aumento_velocidad,
    )

    return intervalo_min, intervalo_max, velocidad_min, velocidad_max
def aplicar_danio(estado, ahora, motivo, sonidos=None):
    """Resta una vida si el personaje no está protegido ni invulnerable."""
    protegido = ahora < estado["escudo_hasta"]
    invulnerable = ahora < estado["invulnerable_hasta"]
    if protegido or invulnerable:
        return

    estado["vidas"] -= 1
    reproducir_efecto(sonidos, "vida")
    estado["invulnerable_hasta"] = ahora + DURACION_INVULNERABILIDAD
    estado["motivo_fin"] = motivo

    # Un golpe empuja al jugador hacia arriba un poco para separarlo del peligro.
    estado["velocidad_y"] = min(estado["velocidad_y"], -5.5)

    if estado["vidas"] <= 0:
        estado["victoria"] = False
        estado["motivo_fin"] = "Te quedaste sin vidas."
        estado["terminada"] = True


def recoger_poder(estado, poder, ahora):
    """Aplica el efecto del power-up recogido por el jugador."""
    tipo = poder["tipo"]
    if tipo == "escudo":
        estado["escudo_hasta"] = ahora + DURACION_ESCUDO
    elif tipo == "salto":
        estado["salto_alto_hasta"] = ahora + DURACION_SALTO_ALTO
    elif tipo == "vida":
        estado["vidas"] += 1
    elif tipo == "tiempo":
        if not estado["tiempo_ya_usado"]:
            estado["puede_controlar_tiempo"] = True
    elif tipo == "teletransporte":
        if not estado["teletransporte_ya_usado"]:
            estado["puede_teletransportarse"] = True


def activar_teletransporte(estado):
    """Coloca al personaje sobre una plataforma superior. Devuelve True si lo logró."""
    jugador = estado["jugador"]
    plataformas_superiores = [
        plataforma for plataforma in estado["plataformas"]
        if plataforma.y < jugador.y - 100
    ]
    if not plataformas_superiores:
        return False

    # Escogemos una de las plataformas superiores más cercanas en altura.
    objetivo = max(plataformas_superiores, key=lambda plataforma: plataforma.y)
    jugador.centerx = objetivo.centerx
    jugador.bottom = objetivo.top
    estado["velocidad_y"] = 0
    estado["en_plataforma"] = True
    estado["puede_teletransportarse"] = False
    return True


def mover_jugador(estado, teclas, teclas_presionadas, ahora):
    """Actualiza el movimiento horizontal y vertical del jugador."""
    jugador = estado["jugador"]
    velocidad_salto = FUERZA_SALTO

    if ahora < estado["salto_alto_hasta"]:
        velocidad_salto *= MULTIPLICADOR_SUPER_SALTO

    # Movimiento lateral.
    moviendo = teclas[pygame.K_LEFT] or teclas[pygame.K_a] or teclas[pygame.K_RIGHT] or teclas[pygame.K_d]

    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        jugador.x -= VELOCIDAD_HORIZONTAL
        estado["mirando_izquierda"] = True

    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        jugador.x += VELOCIDAD_HORIZONTAL
        estado["mirando_izquierda"] = False

    # Hago que el jugador reaparezca por el lado contrario al salir de la pantalla.
    if jugador.right < 0:
        jugador.left = ANCHO
    elif jugador.left > ANCHO:
        jugador.right = 0

    # El salto solo se permite desde una plataforma y se inicia al presionar
    # la tecla, no por mantenerla apretada.
    if teclas_presionadas and estado["en_plataforma"]:
        estado["velocidad_y"] = velocidad_salto
        estado["en_plataforma"] = False

    # Caída por gravedad y movimiento vertical.
    y_anterior = jugador.y
    estado["velocidad_y"] += GRAVEDAD
    jugador.y += int(estado["velocidad_y"])
    estado["en_plataforma"] = False

    # Solo se aterriza en una plataforma al caer, nunca al subir desde abajo.
    if estado["velocidad_y"] > 0:
        pie_anterior = y_anterior + jugador.h

        for plataforma in estado["plataformas"]:
            cruza_plataforma = (
                pie_anterior <= plataforma.top + 3
                and jugador.bottom >= plataforma.top
            )
            esta_encima = jugador.right > plataforma.left and jugador.left < plataforma.right

            if cruza_plataforma and esta_encima:
                jugador.bottom = plataforma.top
                estado["velocidad_y"] = 0
                estado["en_plataforma"] = True
                break

    return moviendo


def actualizar_camara(estado):
    """Actualiza la cámara y registra la altura máxima alcanzada."""
    jugador = estado["jugador"]

    # Cámara vertical: sigue al personaje al subir, sin volver hacia abajo.
    posicion_pantalla_y = jugador.y - estado["camara_y"]
    if posicion_pantalla_y < ALTO * 0.40:
        estado["camara_y"] = jugador.y - ALTO * 0.40

    # Guardo la mejor altura alcanzada sin superar la meta del piso 100.
    # El piso 0 es el inicio; el piso 100 corresponde a ALTURA_META.
    altura_desde_inicio = min(ALTURA_META, max(0, int(520 - jugador.y)))
    if altura_desde_inicio > estado["altura_maxima"]:
        estado["altura_maxima"] = altura_desde_inicio


def actualizar_enemigos(estado, ahora):
    """Genera y actualiza los monstruos y escombros que caen."""
    # El poder de detener el tiempo pausa su aparición y su movimiento.
    if ahora < estado["tiempo_detenido_hasta"]:
        return

    # Calculo la dificultad para determinar la frecuencia y velocidad de los monstruos.
    intervalo_min, intervalo_max, velocidad_min, velocidad_max = calcular_dificultad(estado)

    # Los monstruos aparecen aleatoriamente por encima de la zona visible y caen.
    if ahora >= estado["proximo_enemigo_ms"]:
        tamano = random.randint(30, 38)
        enemigo = {
            "rect": pygame.Rect(
                random.randint(0, ANCHO - tamano),
                int(estado["camara_y"] - tamano),
                tamano,
                tamano,
            ),
            "velocidad": random.randint(
                velocidad_min,
                velocidad_max,
            ),
            "animacion_inicio_ms": ahora,
        }
        estado["enemigos_caida"].append(enemigo)
        estado["proximo_enemigo_ms"] = ahora + random.randint(
            intervalo_min,
            intervalo_max,
        )

    # Elimino los monstruos cuando salen de la pantalla.
    for enemigo in estado["enemigos_caida"][:]:
        enemigo["rect"].y += enemigo["velocidad"]
        if enemigo["rect"].top - estado["camara_y"] > ALTO + 45:
            estado["enemigos_caida"].remove(enemigo)

    # Los escombros aparecen desde arriba y caen con una velocidad aleatoria.
    if ahora >= estado["proximo_escombro_ms"]:
        tamano = random.randint(28, 38)
        escombro = {
            "rect": pygame.Rect(
                random.randint(0, ANCHO - tamano),
                int(estado["camara_y"] - tamano),
                tamano,
                tamano,
            ),
            "velocidad": random.randint(
                VELOCIDAD_ESCOMBRO_MIN,
                VELOCIDAD_ESCOMBRO_MAX,
            ),
        }
        estado["escombros_caida"].append(escombro)
        estado["proximo_escombro_ms"] = ahora + random.randint(
            INTERVALO_ESCOMBRO_MIN,
            INTERVALO_ESCOMBRO_MAX,
        )

    # Elimino los escombros cuando salen de la pantalla.
    for escombro in estado["escombros_caida"][:]:
        escombro["rect"].y += escombro["velocidad"]
        if escombro["rect"].top - estado["camara_y"] > ALTO + 45:
            estado["escombros_caida"].remove(escombro)


def recoger_objetos(estado, ahora, sonidos=None):
    """Gestiona la recolección de objetos y las colisiones con peligros."""
    jugador = estado["jugador"]

    # Retiro cada frasco al tocarlo y sumo los puntos según su tipo.
    puntos_frascos = {
        "verde": 5,
        "azul": PUNTOS_FRASCO_AZUL,
        "dorado": 25,
    }

    for frasco in estado["frascos"][:]:
        rect = frasco["rect"]

        if jugador.colliderect(rect):
            estado["frascos"].remove(frasco)
            estado["puntaje"] += puntos_frascos[frasco["tipo"]]
            reproducir_efecto(sonidos, "punto")

    for poder in estado["poderes"][:]:
        if jugador.colliderect(poder["rect"]):
            recoger_poder(estado, poder, ahora)
            estado["poderes"].remove(poder)

    # Los monstruos que caen descuentan una vida con breve invulnerabilidad.
    for enemigo in estado["enemigos_caida"][:]:
        if jugador.colliderect(enemigo["rect"]):
            aplicar_danio(
                estado,
                ahora,
                "Un monstruo cayó desde arriba y te alcanzó.",
                sonidos,
            )
            estado["enemigos_caida"].remove(enemigo)
            break

    # Los escombros también descuentan una vida y respetan la invulnerabilidad.
    for escombro in estado["escombros_caida"][:]:
        if jugador.colliderect(escombro["rect"]):
            aplicar_danio(
                estado,
                ahora,
                "Un escombro cayó desde arriba y te alcanzó.",
                sonidos,
            )
            estado["escombros_caida"].remove(escombro)
            break


def verificar_fin(estado):
    """Comprueba si el jugador ganó o cayó fuera del edificio."""
    jugador = estado["jugador"]

    # Compruebo primero si el jugador alcanzó la meta del piso 100.
    if estado["altura_maxima"] >= ALTURA_META:
        estado["victoria"] = True
        estado["motivo_fin"] = "Llegaste a la cima del edificio."
        estado["terminada"] = True

    # Solo considero la caída como derrota si todavía no ganó.
    elif jugador.top - estado["camara_y"] > ALTO:
        estado["victoria"] = False
        estado["motivo_fin"] = "Caíste fuera del edificio."
        estado["terminada"] = True


def actualizar_partida(estado, teclas, teclas_presionadas, ahora, sonidos=None):
    """Coordina la actualización de una partida durante un cuadro (frame)."""
    # Actualizo cada parte de la partida en el orden necesario.
    moviendo = mover_jugador(estado, teclas, teclas_presionadas, ahora)
    actualizar_camara(estado)
    actualizar_enemigos(estado, ahora)
    recoger_objetos(estado, ahora, sonidos)
    verificar_fin(estado)

    # Elijo la animación según el movimiento y el estado del jugador.
    if not estado["en_plataforma"]:
        nueva_animacion = "jump"
    elif moviendo:
        nueva_animacion = "run"
    else:
        nueva_animacion = "idle"

    # Reinicio el tiempo solamente cuando cambia la animación.
    if nueva_animacion != estado["animacion"]:
        estado["animacion"] = nueva_animacion
        estado["animacion_inicio_ms"] = ahora

def activar_poderes(estado, evento, ahora):
    """Activa los poderes que requieren pulsar una tecla."""
    if evento.key == pygame.K_r and estado["puede_controlar_tiempo"]:
        estado["tiempo_detenido_hasta"] = ahora + DURACION_TIEMPO_DETENIDO
        estado["puede_controlar_tiempo"] = False
        estado["tiempo_ya_usado"] = True
    elif evento.key == pygame.K_t and estado["puede_teletransportarse"]:
        # Solo se gasta si realmente encontró una plataforma a la cual ir.
        if activar_teletransporte(estado):
            estado["teletransporte_ya_usado"] = True
