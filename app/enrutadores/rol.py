from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.conexion_bd import obtener_sesion
from app.esquemas.rol import RolCreate, RolRead, RolUpdate
from app.servicios import rol_service

router = APIRouter(prefix="/rol", tags=["Rol"])

@router.post("/", response_model=RolRead)
def crear_rol(rol: RolCreate, session: Session = Depends(obtener_sesion)):
    return rol_service.crear_rol(session, rol)

@router.get("/", response_model=list[RolRead])
def listar_rol(session: Session = Depends(obtener_sesion)):
    return rol_service.obtener_rol(session)

@router.put("/{rol_id}", response_model=RolRead)
def actualizar_rol(rol_id: int, rol: RolUpdate, session: Session = Depends(obtener_sesion)):
    rol_actualizado = rol_service.actualizar_rol(session, rol_id, rol)
    if not rol_actualizado:
        raise HTTPException(status_code=404, detail="Rol no encontrado")
    return rol_actualizado

@router.delete("/{rol_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_rol(rol_id: int, session: Session = Depends(obtener_sesion)):
    eliminado = rol_service.eliminar_rol(session, rol_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Rol no encontrado")
    return None