# API Restaurante (FastAPI + sqlite3)

Backend con base de datos SQLite local (archivo `restaurante.db`, se crea solo en la carpeta del proyecto).

## Cómo correrlo

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abre http://127.0.0.1:8000/docs para usar Swagger.

## Orden recomendado para probar

1. `POST /api/v1/espacios/` -> `{"nombre": "Terraza"}`
2. `POST /api/v1/mesas/` -> `{"numero": 1, "espacio_id": 1}`
3. `POST /api/v1/sillas/` -> `{"mesa_id": 1}`
4. `POST /api/v1/platos/` y `POST /api/v1/trabajadores/`

(El `id` no hace falta enviarlo: lo genera la base de datos.)

## Estructura

```
restaurante/
├── app/
│   ├── main.py              # Punto de entrada: crea la app, tablas al arrancar, cierra la conexión al apagar
│   ├── api/v1/
│   │   ├── api.py           # Junta todos los routers de v1
│   │   └── endpoints/       # Un archivo por recurso (platos, trabajadores, espacios, mesas, sillas)
│   ├── core/config.py       # Configuración (lee .env)
│   ├── db/
│   │   ├── session.py       # CONEXION global (se abre una vez y vive hasta cerrar el programa)
│   │   └── base.py          # Crea las tablas que no existan
│   ├── models/              # Definición de cada tabla
│   ├── schemas/             # Una clase por entidad (Pydantic)
│   └── crud/                # Consultas SQL de cada entidad
├── .env / .env.example
├── requirements.txt
└── README.md
```
