from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.conexion_bd import obtener_sesion
from app.esquemas.producto import ProductoCreate, ProductoRead, ProductoUpdate
from app.servicios import producto_service

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.post("/", response_model=ProductoRead)
def crear_producto(producto: ProductoCreate, session: Session = Depends(obtener_sesion)):
    return producto_service.crear_producto(session, producto)

@router.get("/", response_model=list[ProductoRead])
def listar_productos(session: Session = Depends(obtener_sesion)):
    return producto_service.obtener_productos(session)

@router.put("/{producto_id}", response_model=ProductoRead)
def actualizar_producto(producto_id: int, producto: ProductoUpdate, session: Session = Depends(obtener_sesion)):
    producto_actualizado = producto_service.actualizar_producto(session, producto_id, producto)
    if not producto_actualizado:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto_actualizado

@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_producto(producto_id: int, session: Session = Depends(obtener_sesion)):
    eliminado = producto_service.eliminar_producto(session, producto_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return None