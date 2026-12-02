import sys
from pathlib import Path


# ============================================================================
# CONFIGURACIÓN Y CONSTANTES DEL JUEGO
# ============================================================================
ANCHO = 800
ALTO = 600
FPS = 60

# Colores de la ambientación oscura.
COLOR_FONDO = (18, 20, 31)
COLOR_PANEL = (35, 37, 53)
COLOR_TEXTO = (238, 238, 242)
COLOR_SECUNDARIO = (177, 181, 198)
COLOR_PLATAFORMA = (100, 190, 145)
COLOR_JUGADOR = (245, 190, 90)
COLOR_FRASCO = (90, 205, 230)

# Colores y velocidades del fondo con efecto parallax.
COLOR_CIELO_SUPERIOR = (18, 24, 48)
COLOR_CIELO_INFERIOR = (75, 55, 105)

COLOR_NUBE_LEJANA = (65, 65, 105)
COLOR_NUBE_CERCANA = (105, 85, 135)

VELOCIDAD_NUBES_LEJANAS = 0.20
VELOCIDAD_NUBES_CERCANAS = 0.45

# Velocidades horizontales de las nubes en píxeles por segundo.
VELOCIDAD_HORIZONTAL_LEJANA = 8
VELOCIDAD_HORIZONTAL_CERCANA = 18
# Física y movimiento. Estos números se ajustan probando el juego.
GRAVEDAD = 0.55
FUERZA_SALTO = -13.5
VELOCIDAD_HORIZONTAL = 6

# Las plataformas se mantienen a una distancia alcanzable con un salto normal.
# También se limita cuánto puede desplazarse cada plataforma respecto de la anterior.
SEPARACION_PLATAFORMA_MIN = 68
SEPARACION_PLATAFORMA_MAX = 92
DESPLAZAMIENTO_PLATAFORMA_MAX = 120

# Los enemigos nuevos aparecen con pausas aleatorias y caen desde arriba.
INTERVALO_ENEMIGO_MIN = 1600
INTERVALO_ENEMIGO_MAX = 3200
VELOCIDAD_ENEMIGO_MIN = 4
VELOCIDAD_ENEMIGO_MAX = 6

# La dificultad aumenta cada 10 pisos alcanzados.
PISOS_POR_NIVEL_DIFICULTAD = 10

# Reduzco los intervalos para que los enemigos aparezcan más seguido.
REDUCCION_INTERVALO_POR_NIVEL = 100
INTERVALO_ENEMIGO_MIN_LIMITE = 800
INTERVALO_ENEMIGO_MAX_LIMITE = 1600

# Aumento la velocidad de caída sin hacer que los enemigos sean imposibles de esquivar.
AUMENTO_VELOCIDAD_POR_NIVEL = 1
VELOCIDAD_ENEMIGO_MIN_LIMITE = 7
VELOCIDAD_ENEMIGO_MAX_LIMITE = 9

# Los escombros caen con menor frecuencia que los monstruos.
INTERVALO_ESCOMBRO_MIN = 4500
INTERVALO_ESCOMBRO_MAX = 6500
VELOCIDAD_ESCOMBRO_MIN = 5
VELOCIDAD_ESCOMBRO_MAX = 7
# Tamaño de los objetos del juego.
ANCHO_JUGADOR = 36
ALTO_JUGADOR = 44
ANCHO_PLATAFORMA = 105
ALTO_PLATAFORMA = 15

# La partida termina con victoria al alcanzar el piso 100.
# Cada piso representa 500 píxeles de ascenso, medidos desde el piso 0.
MAX_PISOS = 100
ALTURA_POR_PISO = 500
ALTURA_META = MAX_PISOS * ALTURA_POR_PISO

# Duraciones de poderes temporales, expresadas en milisegundos.
DURACION_ESCUDO = 10_000
DURACION_SALTO_ALTO = 5 * 60 * 1000
DURACION_TIEMPO_DETENIDO = 3_000

# Probabilidades y valores de los objetos y poderes.
PROBABILIDAD_FRASCO = 0.27
PROBABILIDAD_POWER_UP = 0.075
INDICE_PODER_VIDA_EXTRA = 12
DURACION_INVULNERABILIDAD = 1300
MULTIPLICADOR_SUPER_SALTO = 1.35
PUNTOS_FRASCO_AZUL = 10

# Rutas del proyecto. Se distinguen dos casos:
# - Ejecutable de PyInstaller (.exe): los assets se descomprimen en una carpeta
#   temporal (sys._MEIPASS) que se borra al cerrar el juego. Por eso la base de
#   datos se guarda junto al .exe, para que el ranking no se pierda.
# - Código fuente: se detecta la raíz del proyecto tanto si se ejecuta
#   src/main.py como main.py desde la carpeta principal del repositorio.
if getattr(sys, "frozen", False):
    CARPETA_PROYECTO = Path(sys._MEIPASS)
    CARPETA_DATOS = Path(sys.executable).resolve().parent
else:
    CARPETA_SCRIPT = Path(__file__).resolve().parent
    CARPETA_PROYECTO = CARPETA_SCRIPT.parent if CARPETA_SCRIPT.name == "src" else CARPETA_SCRIPT
    CARPETA_DATOS = CARPETA_PROYECTO

RUTA_BASE_DATOS = CARPETA_DATOS / "database" / "ranking.db"

# Audios que el juego intenta cargar desde la carpeta de recursos.
RUTA_SONIDOS = CARPETA_PROYECTO / "assets" / "sounds"
RUTA_PANEL_HUD = CARPETA_PROYECTO / "assets" / "images" / "ui" / "hud_panel.png"
RUTA_SPRITES = CARPETA_PROYECTO / "assets" / "images" / "kenney_1bit_sprites"
RUTA_SPRITES_CYBORG = CARPETA_PROYECTO / "assets" / "images" / "foozle_cyborg"
RUTA_SPRITES_SPRITEPILOT = CARPETA_PROYECTO / "assets" / "images" / "spritepilot_creatures"
RUTA_SPRITES_MAGIC = CARPETA_PROYECTO / "assets" / "images" / "spritepilot_magic"
RUTA_SPRITES_LIFE = CARPETA_PROYECTO / "assets" / "images" / "life_milestone"
RUTA_SPRITES_POTIONS = CARPETA_PROYECTO / "assets" / "images" / "potions"
RUTA_SPRITES_WINGBOOTS = CARPETA_PROYECTO / "assets" / "images" / "wingboots"
RUTA_FUENTE = CARPETA_PROYECTO / "assets" / "fonts" / "Kenney Pixel.ttf"

NOMBRES_AUDIO = {
    "musica": ("musica", "music", "background_music"),
    "game_over": ("game_over", "gameover"),
    "punto": ("punto", "recoger_punto", "collect_point", "collect"),
    "vida": ("choque", "perder_vida", "vida_perdida", "lose_life", "hit"),
}

EXTENSIONES_MUSICA = (".ogg", ".mp3", ".wav")
EXTENSIONES_EFECTO = (".wav", ".ogg")