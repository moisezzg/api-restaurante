import sqlite3
from app.core.config import RAIZ, configuracion

_ruta = configuracion.RUTA_BD
if _ruta != ":memory:":
    _ruta = str(RAIZ / _ruta)  # así el .db siempre queda en la carpeta del proyecto

# Conexión GLOBAL: se abre una sola vez al importar este módulo (al arrancar)
# y se queda abierta hasta que main.py la cierra al apagar el programa.
CONEXION = sqlite3.connect(_ruta, check_same_thread=False)
CONEXION.row_factory = sqlite3.Row            # filas accesibles por nombre de columna
CONEXION.execute("PRAGMA foreign_keys = ON")  # SQLite las ignora si no lo activas
