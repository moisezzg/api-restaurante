import sqlite3
from pydantic import BaseModel


class Mesa(BaseModel):
    id: int | None = None  # lo genera la base de datos
    numero: int
    espacio_id: int | None = None

    @classmethod
    def desde_fila(cls, fila: sqlite3.Row) -> "Mesa":
        return cls(**dict(fila))
