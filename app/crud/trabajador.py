from app.db.session import CONEXION
from app.schemas.trabajador import Trabajador


def crear(trabajador: Trabajador) -> Trabajador:
    with CONEXION:
        cursor = CONEXION.execute(
            "INSERT INTO trabajadores (nombre, cargo, salario) VALUES (?, ?, ?)",
            (trabajador.nombre, trabajador.cargo, trabajador.salario),
        )
    return trabajador.model_copy(update={"id": cursor.lastrowid})


def listar() -> list[Trabajador]:
    filas = CONEXION.execute("SELECT * FROM trabajadores").fetchall()
    return [Trabajador.desde_fila(fila) for fila in filas]


def eliminar(trabajador_id: int) -> bool:
    with CONEXION:
        cursor = CONEXION.execute("DELETE FROM trabajadores WHERE id = ?", (trabajador_id,))
    return cursor.rowcount > 0
