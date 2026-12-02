class Mesa:
    TABLA = "mesas"
    SQL_CREAR = """
        CREATE TABLE mesas (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            numero     INTEGER NOT NULL UNIQUE,
            espacio_id INTEGER REFERENCES espacios(id)
        )
    """
