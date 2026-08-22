from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.conexion_bd import obtener_sesion
from app.esquemas.usuario import UsuarioCreate, UsuarioRead, UsuarioUpdate
from app.servicios import usuario_service

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.post("/", response_model=UsuarioRead)
def crear_usuario(usuario: UsuarioCreate, session: Session = Depends(obtener_sesion)):
    return usuario_service.crear_usuario(session, usuario)

@router.get("/", response_model=list[UsuarioRead])
def listar_usuarios(session: Session = Depends(obtener_sesion)):
    return usuario_service.obtener_usuarios(session)

@router.put("/{usuario_id}", response_model=UsuarioRead)
def actualizar_usuario(usuario_id: int, usuario: UsuarioUpdate, session: Session = Depends(obtener_sesion)):
    usuario_actualizado = usuario_service.actualizar_usuario(session, usuario_id, usuario)
    if not usuario_actualizado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario_actualizado

@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_usuario(usuario_id: int, session: Session = Depends(obtener_sesion)):
    eliminado = usuario_service.eliminar_usuario(session, usuario_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return None