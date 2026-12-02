import sqlite3
from pydantic import BaseModel


class Silla(BaseModel):
    id: int | None = None  # lo genera la base de datos
    mesa_id: int

    @classmethod
    def desde_fila(cls, fila: sqlite3.Row) -> "Silla":
        return cls(**dict(fila))
