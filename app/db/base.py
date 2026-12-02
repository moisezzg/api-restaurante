from app.db.session import CONEXION
from app.models.espacio import Espacio
from app.models.mesa import Mesa
from app.models.silla import Silla
from app.models.plato import Plato
from app.models.trabajador import Trabajador

# Orden importa: primero las tablas de las que otras dependen (llaves foráneas)
TABLAS = [Espacio, Mesa, Silla, Plato, Trabajador]


def crear_tablas():
    """Crea solo las tablas que todavía no existen en la base de datos."""
    consulta = "SELECT name FROM sqlite_master WHERE type = 'table'"
    existentes = {fila["name"] for fila in CONEXION.execute(consulta).fetchall()}

    for tabla in TABLAS:
        if tabla.TABLA in existentes:
            print(f"Tabla '{tabla.TABLA}' ya existe, no se crea")
        else:
            CONEXION.execute(tabla.SQL_CREAR)
            print(f"Tabla '{tabla.TABLA}' creada")
    CONEXION.commit()
