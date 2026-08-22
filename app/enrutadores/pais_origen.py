from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.conexion_bd import obtener_sesion
from app.esquemas.pais_origen import PaisOrigenCreate, PaisOrigenRead, PaisOrigenUpdate
from app.servicios import pais_origen_service

router = APIRouter(prefix="/paises", tags=["Paises de Origen"])

@router.post("/", response_model=PaisOrigenRead)
def crear_pais(pais: PaisOrigenCreate, session: Session = Depends(obtener_sesion)):
    return pais_origen_service.crear_pais_origen(session, pais)

@router.get("/", response_model=list[PaisOrigenRead])
def listar_paises(session: Session = Depends(obtener_sesion)):
    return pais_origen_service.obtener_paises_origen(session)

@router.put("/{pais_id}", response_model=PaisOrigenRead)
def actualizar_pais(pais_id: int, pais: PaisOrigenUpdate, session: Session = Depends(obtener_sesion)):
    pais_actualizado = pais_origen_service.actualizar_pais_origen(session, pais_id, pais)
    if not pais_actualizado:
        raise HTTPException(status_code=404, detail="País de origen no encontrado")
    return pais_actualizado

@router.delete("/{pais_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_pais(pais_id: int, session: Session = Depends(obtener_sesion)):
    eliminado = pais_origen_service.eliminar_pais_origen(session, pais_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="País de origen no encontrado")
    return None