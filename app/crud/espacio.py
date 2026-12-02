from app.db.session import CONEXION
from app.schemas.espacio import Espacio


def crear(espacio: Espacio) -> Espacio:
    with CONEXION:  # confirma (commit) al terminar; revierte si hay error
        cursor = CONEXION.execute("INSERT INTO espacios (nombre) VALUES (?)", (espacio.nombre,))
    return espacio.model_copy(update={"id": cursor.lastrowid})


def listar() -> list[Espacio]:
    filas = CONEXION.execute("SELECT * FROM espacios").fetchall()
    return [Espacio.desde_fila(fila) for fila in filas]


def eliminar(espacio_id: int) -> bool:
    with CONEXION:
        cursor = CONEXION.execute("DELETE FROM espacios WHERE id = ?", (espacio_id,))
    return cursor.rowcount > 0
