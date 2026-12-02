import sqlite3
from fastapi import APIRouter, HTTPException
from app.crud import espacio as crud_espacio
from app.schemas.espacio import Espacio

router = APIRouter(prefix="/espacios", tags=["Espacios"])


# async def: todo corre en un solo hilo, así la conexión global nunca se usa a la vez desde dos hilos
@router.post("/", response_model=Espacio)
async def crear_espacio(espacio: Espacio):
    return crud_espacio.crear(espacio)


@router.get("/", response_model=list[Espacio])
async def listar_espacios():
    return crud_espacio.listar()


@router.delete("/{espacio_id}")
async def eliminar_espacio(espacio_id: int):
    try:
        eliminado = crud_espacio.eliminar(espacio_id)
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="El espacio tiene mesas asignadas")
    if not eliminado:
        raise HTTPException(status_code=404, detail="Espacio no encontrado")
    return {"mensaje": "Espacio eliminado"}
