from fastapi import APIRouter, HTTPException
from app.crud import trabajador as crud_trabajador
from app.schemas.trabajador import Trabajador

router = APIRouter(prefix="/trabajadores", tags=["Trabajadores"])


@router.post("/", response_model=Trabajador)
async def crear_trabajador(trabajador: Trabajador):
    return crud_trabajador.crear(trabajador)


@router.get("/", response_model=list[Trabajador])
async def listar_trabajadores():
    return crud_trabajador.listar()


@router.delete("/{trabajador_id}")
async def eliminar_trabajador(trabajador_id: int):
    if not crud_trabajador.eliminar(trabajador_id):
        raise HTTPException(status_code=404, detail="Trabajador no encontrado")
    return {"mensaje": "Trabajador eliminado"}
