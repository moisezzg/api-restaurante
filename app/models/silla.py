class Silla:
    TABLA = "sillas"
    SQL_CREAR = """
        CREATE TABLE sillas (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            mesa_id INTEGER NOT NULL REFERENCES mesas(id)
        )
    """
