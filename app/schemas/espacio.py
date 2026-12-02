import sqlite3
from pydantic import BaseModel


class Espacio(BaseModel):
    id: int | None = None  # lo genera la base de datos
    nombre: str

    @classmethod
    def desde_fila(cls, fila: sqlite3.Row) -> "Espacio":
        return cls(**dict(fila))
