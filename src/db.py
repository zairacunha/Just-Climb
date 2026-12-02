
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

from config import RUTA_BASE_DATOS


def preparar_base_datos(ruta=None):
    """Crea la carpeta y la tabla del ranking si todavía no existen."""
    ruta = Path(ruta) if ruta else RUTA_BASE_DATOS
    ruta.parent.mkdir(parents=True, exist_ok=True)

    # Uso closing para asegurarme de que la conexión se cierre al terminar el bloque.
    with closing(sqlite3.connect(str(ruta))) as conexion:
        conexion.execute(
            """
            CREATE TABLE IF NOT EXISTS ranking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                puntaje INTEGER NOT NULL,
                fecha TEXT NOT NULL,
                piso INTEGER NOT NULL
            )
            """
        )
        conexion.commit()
    return ruta


def guardar_puntaje(nombre, puntaje, piso, ruta=None):
    """Guarda el resultado de una partida en SQLite."""
    ruta = preparar_base_datos(ruta)
    nombre = nombre.strip() or "Jugador"
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")

    with closing(sqlite3.connect(str(ruta))) as conexion:
        conexion.execute(
            "INSERT INTO ranking (nombre, puntaje, fecha, piso) VALUES (?, ?, ?, ?)",
            (nombre[:20], int(puntaje), fecha, int(piso)),
        )
        conexion.commit()


def obtener_mejores_puntajes(ruta=None):
    """Devuelve una lista con los cinco mejores resultados guardados."""
    ruta = preparar_base_datos(ruta)

    with closing(sqlite3.connect(str(ruta))) as conexion:
        filas = conexion.execute(
            """
            SELECT nombre, puntaje, fecha, piso
            FROM ranking
            ORDER BY puntaje DESC, id ASC
            LIMIT 5
            """
        ).fetchall()

    return filas
