class Trabajador:
    TABLA = "trabajadores"
    SQL_CREAR = """
        CREATE TABLE trabajadores (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre  TEXT NOT NULL,
            cargo   TEXT NOT NULL,
            salario REAL NOT NULL
        )
    """
