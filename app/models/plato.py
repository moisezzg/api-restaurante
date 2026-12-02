class Plato:
    TABLA = "platos"
    SQL_CREAR = """
        CREATE TABLE platos (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL
        )
    """
