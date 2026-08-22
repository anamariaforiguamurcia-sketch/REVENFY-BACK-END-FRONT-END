from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.conexion_bd import obtener_sesion
from app.esquemas.pedido import PedidoCreate, PedidoRead, PedidoUpdate
from app.servicios import pedido_service

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

@router.post("/", response_model=PedidoRead)
def crear_pedido(pedido_in: PedidoCreate, session: Session = Depends(obtener_sesion)):
    return pedido_service.crear_pedido_con_transaccion(session, pedido_in)

@router.get("/", response_model=list[PedidoRead])
def listar_pedidos(session: Session = Depends(obtener_sesion)):
    return pedido_service.obtener_pedidos(session)

@router.put("/{pedido_id}", response_model=PedidoRead)
def actualizar_pedido(pedido_id: int, pedido_in: PedidoUpdate, session: Session = Depends(obtener_sesion)):
    pedido_actualizado = pedido_service.actualizar_pedido(session, pedido_id, pedido_in)
    if not pedido_actualizado:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido_actualizado

@router.delete("/{pedido_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_pedido(pedido_id: int, session: Session = Depends(obtener_sesion)):
    eliminado = pedido_service.eliminar_pedido(session, pedido_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return None