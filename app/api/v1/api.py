from fastapi import APIRouter
from app.api.v1.endpoints import espacios, mesas, sillas, platos, trabajadores

api_router = APIRouter()
api_router.include_router(espacios.router)
api_router.include_router(mesas.router)
api_router.include_router(sillas.router)
api_router.include_router(platos.router)
api_router.include_router(trabajadores.router)
