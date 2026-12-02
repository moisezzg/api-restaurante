from app.db.session import CONEXION
from app.schemas.silla import Silla


def crear(silla: Silla) -> Silla:
    with CONEXION:
        cursor = CONEXION.execute("INSERT INTO sillas (mesa_id) VALUES (?)", (silla.mesa_id,))
    return silla.model_copy(update={"id": cursor.lastrowid})


def listar() -> list[Silla]:
    filas = CONEXION.execute("SELECT * FROM sillas").fetchall()
    return [Silla.desde_fila(fila) for fila in filas]


def eliminar(silla_id: int) -> bool:
    with CONEXION:
        cursor = CONEXION.execute("DELETE FROM sillas WHERE id = ?", (silla_id,))
    return cursor.rowcount > 0
