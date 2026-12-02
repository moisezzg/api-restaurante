from app.db.session import CONEXION
from app.schemas.mesa import Mesa


def crear(mesa: Mesa) -> Mesa:
    with CONEXION:
        cursor = CONEXION.execute(
            "INSERT INTO mesas (numero, espacio_id) VALUES (?, ?)",
            (mesa.numero, mesa.espacio_id),
        )
    return mesa.model_copy(update={"id": cursor.lastrowid})


def listar() -> list[Mesa]:
    filas = CONEXION.execute("SELECT * FROM mesas").fetchall()
    return [Mesa.desde_fila(fila) for fila in filas]


def eliminar(mesa_id: int) -> bool:
    with CONEXION:
        cursor = CONEXION.execute("DELETE FROM mesas WHERE id = ?", (mesa_id,))
    return cursor.rowcount > 0
