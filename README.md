# API Restaurante FastAPI + sqlite3

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Se abre en http://127.0.0.1:8000/docs para el Swagger.

```
api-restaurante/
├── app/
│   ├── main.py              # entry
│   ├── api/v1/
│   │   ├── api.py           # routers de v1
│   │   └── endpoints/       # (platos, trabajadores, espacios, mesas, sillas)
│   ├── core/config.py       # lee .env
│   ├── db/
│   │   ├── session.py       # CONEXION global
│   │   └── base.py          # crea las tablas que no existan (una sola vez)
│   ├── models/              # definicion de cada tabla
│   ├── schemas/             # clase por entidad (Pydantic)
│   └── crud/                # consultas de cada entidad
├── .env / .env.example
├── requirements.txt
└── README.md
```
