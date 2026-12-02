import sqlite3
from pydantic import BaseModel


class Trabajador(BaseModel):
    id: int | None = None  # lo genera la base de datos
    nombre: str
    cargo: str
    salario: float

    @classmethod
    def desde_fila(cls, fila: sqlite3.Row) -> "Trabajador":
        return cls(**dict(fila))
