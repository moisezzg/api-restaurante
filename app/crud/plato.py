from app.db.session import CONEXION
from app.schemas.plato import Plato


def crear(plato: Plato) -> Plato:
    with CONEXION:
        cursor = CONEXION.execute(
            "INSERT INTO platos (nombre, precio) VALUES (?, ?)",
            (plato.nombre, plato.precio),
        )
    return plato.model_copy(update={"id": cursor.lastrowid})


def listar() -> list[Plato]:
    filas = CONEXION.execute("SELECT * FROM platos").fetchall()
    return [Plato.desde_fila(fila) for fila in filas]


def obtener(plato_id: int) -> Plato | None:
    fila = CONEXION.execute("SELECT * FROM platos WHERE id = ?", (plato_id,)).fetchone()
    return Plato.desde_fila(fila) if fila else None


def actualizar(plato_id: int, plato: Plato) -> Plato | None:
    with CONEXION:
        cursor = CONEXION.execute(
            "UPDATE platos SET nombre = ?, precio = ? WHERE id = ?",
            (plato.nombre, plato.precio, plato_id),
        )
    if cursor.rowcount == 0:
        return None
    return plato.model_copy(update={"id": plato_id})


def eliminar(plato_id: int) -> bool:
    with CONEXION:
        cursor = CONEXION.execute("DELETE FROM platos WHERE id = ?", (plato_id,))
    return cursor.rowcount > 0
