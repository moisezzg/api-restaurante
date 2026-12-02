from fastapi import APIRouter, HTTPException
from app.crud import plato as crud_plato
from app.schemas.plato import Plato

router = APIRouter(prefix="/platos", tags=["Platos"])


@router.post("/", response_model=Plato)
async def crear_plato(plato: Plato):
    return crud_plato.crear(plato)


@router.get("/", response_model=list[Plato])
async def listar_platos():
    return crud_plato.listar()


@router.get("/{plato_id}", response_model=Plato)
async def obtener_plato(plato_id: int):
    plato = crud_plato.obtener(plato_id)
    if plato is None:
        raise HTTPException(status_code=404, detail="Plato no encontrado")
    return plato


@router.put("/{plato_id}", response_model=Plato)
async def actualizar_plato(plato_id: int, plato: Plato):
    actualizado = crud_plato.actualizar(plato_id, plato)
    if actualizado is None:
        raise HTTPException(status_code=404, detail="Plato no encontrado")
    return actualizado


@router.delete("/{plato_id}")
async def eliminar_plato(plato_id: int):
    if not crud_plato.eliminar(plato_id):
        raise HTTPException(status_code=404, detail="Plato no encontrado")
    return {"mensaje": "Plato eliminado"}
