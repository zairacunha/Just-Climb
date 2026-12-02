import pygame

from config import (
    NOMBRES_AUDIO,
    EXTENSIONES_MUSICA,
    EXTENSIONES_EFECTO,
    RUTA_SONIDOS,
)


def cargar_sonidos():
    """Carga los audios disponibles; el juego sigue funcionando si faltan."""
    sonidos = {"musica": False, "game_over": None, "punto": None, "vida": None}

    # Algunas computadoras o entornos de prueba no tienen dispositivo de audio.
    # En ese caso se desactiva el sonido sin impedir que el juego abra.
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
    except pygame.error as error:
        print("Aviso: no se pudo iniciar el audio; el juego continuará sin sonido. {}".format(error))
        return sonidos

    for clave, nombres in NOMBRES_AUDIO.items():
        extensiones = EXTENSIONES_MUSICA if clave == "musica" else EXTENSIONES_EFECTO
        ruta_audio = None

        # Se aceptan algunos nombres comunes para no exigir un nombre único.
        for nombre in nombres:
            for extension in extensiones:
                candidato = RUTA_SONIDOS / (nombre + extension)
                if candidato.is_file():
                    ruta_audio = candidato
                    break
            if ruta_audio:
                break

        if ruta_audio is None:
            print("Aviso: falta el audio '{}'; se omitirá ese sonido.".format(clave))
            continue

        try:
            if clave == "musica":
                pygame.mixer.music.load(str(ruta_audio))
                sonidos[clave] = True
            else:
                sonidos[clave] = pygame.mixer.Sound(str(ruta_audio))
        except pygame.error as error:
            print("Aviso: no se pudo cargar '{}': {}".format(ruta_audio.name, error))

    return sonidos


def iniciar_musica(sonidos):
    """Reproduce la música de fondo en bucle si se pudo cargar."""
    if sonidos.get("musica"):
        try:
            pygame.mixer.music.play(-1)
        except pygame.error:
            pass


def detener_musica():
    """Detiene la música de fondo, por ejemplo al terminar la partida."""
    try:
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
    except pygame.error:
        pass


def reproducir_efecto(sonidos, nombre):
    """Reproduce un efecto disponible sin interrumpir el juego si falla."""
    efecto = sonidos.get(nombre) if sonidos else None
    if efecto is not None:
        try:
            efecto.play()
        except pygame.error:
            pass
