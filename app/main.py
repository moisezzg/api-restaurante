from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.v1.api import api_router
from app.core.config import configuracion
from app.db.base import crear_tablas
from app.db.session import CONEXION


@asynccontextmanager
async def ciclo_de_vida(app: FastAPI):
    crear_tablas()    # al arrancar: crea solo las tablas que falten
    yield
    CONEXION.close()  # al apagar: cierra la conexión global


app = FastAPI(title=configuracion.NOMBRE_APP, lifespan=ciclo_de_vida)
app.include_router(api_router, prefix=configuracion.PREFIJO_API)
