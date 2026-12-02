import sqlite3
from pydantic import BaseModel


class Plato(BaseModel):
    id: int | None = None  # lo genera la base de datos
    nombre: str
    precio: float

    @classmethod
    def desde_fila(cls, fila: sqlite3.Row) -> "Plato":
        return cls(**dict(fila))
