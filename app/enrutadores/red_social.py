from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.conexion_bd import obtener_sesion
from app.esquemas.red_social import RedSocialCreate, RedSocialRead, RedSocialUpdate
from app.servicios import red_social_service

router = APIRouter(prefix="/redes-sociales", tags=["Redes Sociales"])

@router.post("/", response_model=RedSocialRead)
def crear_red_social(red: RedSocialCreate, session: Session = Depends(obtener_sesion)):
    return red_social_service.crear_red_social(session, red)

@router.get("/", response_model=list[RedSocialRead])
def listar_redes_sociales(session: Session = Depends(obtener_sesion)):
    return red_social_service.obtener_redes_sociales(session)

@router.put("/{red_id}", response_model=RedSocialRead)
def actualizar_red_social(red_id: int, red: RedSocialUpdate, session: Session = Depends(obtener_sesion)):
    red_actualizada = red_social_service.actualizar_red_social(session, red_id, red)
    if not red_actualizada:
        raise HTTPException(status_code=404, detail="Red social no encontrada")
    return red_actualizada

@router.delete("/{red_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_red_social(red_id: int, session: Session = Depends(obtener_sesion)):
    eliminado = red_social_service.eliminar_red_social(session, red_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Red social no encontrada")
    return None