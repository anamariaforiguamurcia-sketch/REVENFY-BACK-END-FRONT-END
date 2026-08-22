from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.conexion_bd import obtener_sesion
from app.esquemas.categoria import CategoriaCreate, CategoriaRead, CategoriaUpdate
from app.servicios import categoria_service

router = APIRouter(prefix="/categorias", tags=["Categorias"])

@router.post("/", response_model=CategoriaRead)
def crear_categoria(categoria: CategoriaCreate, session: Session = Depends(obtener_sesion)):
    return categoria_service.crear_categoria(session, categoria)

@router.get("/", response_model=list[CategoriaRead])
def listar_categorias(session: Session = Depends(obtener_sesion)):
    return categoria_service.obtener_categorias(session)

@router.put("/{categoria_id}", response_model=CategoriaRead)
def actualizar_categoria(categoria_id: int, categoria: CategoriaUpdate, session: Session = Depends(obtener_sesion)):
    categoria_actualizada = categoria_service.actualizar_categoria(session, categoria_id, categoria)
    if not categoria_actualizada:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria_actualizada

@router.delete("/{categoria_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_categoria(categoria_id: int, session: Session = Depends(obtener_sesion)):
    eliminado = categoria_service.eliminar_categoria(session, categoria_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return None