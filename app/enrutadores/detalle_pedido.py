from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.conexion_bd import obtener_sesion
from app.esquemas.detalle_pedido import DetallePedidoCreate, DetallePedidoRead, DetallePedidoUpdate
from app.servicios import detalle_pedido_service

router = APIRouter(prefix="/detalles-pedido", tags=["Detalles de Pedido"])

@router.post("/", response_model=DetallePedidoRead)
def crear_detalle_pedido(detalle: DetallePedidoCreate, session: Session = Depends(obtener_sesion)):
    return detalle_pedido_service.crear_detalle_pedido(session, detalle)

@router.get("/", response_model=list[DetallePedidoRead])
def listar_detalles_pedido(session: Session = Depends(obtener_sesion)):
    return detalle_pedido_service.obtener_detalles_pedido(session)

@router.put("/{detalle_id}", response_model=DetallePedidoRead)
def actualizar_detalle_pedido(detalle_id: int, detalle: DetallePedidoUpdate, session: Session = Depends(obtener_sesion)):
    detalle_actualizado = detalle_pedido_service.actualizar_detalle_pedido(session, detalle_id, detalle)
    if not detalle_actualizado:
        raise HTTPException(status_code=404, detail="Detalle de pedido no encontrado")
    return detalle_actualizado

@router.delete("/{detalle_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_detalle_pedido(detalle_id: int, session: Session = Depends(obtener_sesion)):
    eliminado = detalle_pedido_service.eliminar_detalle_pedido(session, detalle_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Detalle de pedido no encontrado")
    return None