class Espacio:
    TABLA = "espacios"
    SQL_CREAR = """
        CREATE TABLE espacios (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL
        )
    """
