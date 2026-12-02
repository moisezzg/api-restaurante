import sqlite3
from fastapi import APIRouter, HTTPException
from app.crud import mesa as crud_mesa
from app.schemas.mesa import Mesa

router = APIRouter(prefix="/mesas", tags=["Mesas"])


@router.post("/", response_model=Mesa)
async def crear_mesa(mesa: Mesa):
    try:
        return crud_mesa.crear(mesa)
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Número de mesa repetido o espacio inexistente")


@router.get("/", response_model=list[Mesa])
async def listar_mesas():
    return crud_mesa.listar()


@router.delete("/{mesa_id}")
async def eliminar_mesa(mesa_id: int):
    try:
        eliminada = crud_mesa.eliminar(mesa_id)
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="La mesa tiene sillas asignadas")
    if not eliminada:
        raise HTTPException(status_code=404, detail="Mesa no encontrada")
    return {"mensaje": "Mesa eliminada"}
