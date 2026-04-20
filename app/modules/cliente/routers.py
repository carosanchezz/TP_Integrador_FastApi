from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List
from . import schemas, services

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.post("/", response_model=schemas.ClienteRead, status_code=201)
def crear(cliente: schemas.ClienteCreate):
    try:
        return services.crear(cliente)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[schemas.ClienteRead])
def listar(skip: int = Query(0), limit: int = Query(10)):
    return services.obtener_todos(skip, limit)


@router.get("/{id}", response_model=schemas.ClienteRead)
def obtener(id: int = Path(..., gt=0)):
    cliente = services.obtener_por_id(id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente


@router.put("/{id}", response_model=schemas.ClienteRead)
def actualizar(cliente: schemas.ClienteCreate, id: int):
    actualizado = services.actualizar(id, cliente)
    if not actualizado:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return actualizado


@router.put("/{id}/desactivar", response_model=schemas.ClienteRead)
def desactivar(id: int):
    cliente = services.desactivar(id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente