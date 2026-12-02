import sqlite3
from fastapi import APIRouter, HTTPException
from app.crud import silla as crud_silla
from app.schemas.silla import Silla

router = APIRouter(prefix="/sillas", tags=["Sillas"])


@router.post("/", response_model=Silla)
async def crear_silla(silla: Silla):
    try:
        return crud_silla.crear(silla)
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="La mesa indicada no existe")


@router.get("/", response_model=list[Silla])
async def listar_sillas():
    return crud_silla.listar()


@router.delete("/{silla_id}")
async def eliminar_silla(silla_id: int):
    if not crud_silla.eliminar(silla_id):
        raise HTTPException(status_code=404, detail="Silla no encontrada")
    return {"mensaje": "Silla eliminada"}
