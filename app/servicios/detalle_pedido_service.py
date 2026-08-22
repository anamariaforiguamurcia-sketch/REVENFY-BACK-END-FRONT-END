from sqlmodel import Session, select
from app.modelos.detalle_pedido import DetallePedido
from app.esquemas.detalle_pedido import DetallePedidoCreate, DetallePedidoUpdate

def crear_detalle_pedido(session: Session, detalle_in: DetallePedidoCreate) -> DetallePedido:
    db_detalle = DetallePedido.model_validate(detalle_in)
    session.add(db_detalle)
    session.commit()
    session.refresh(db_detalle)
    return db_detalle

def obtener_detalles_pedido(session: Session):
    return session.exec(select(DetallePedido)).all()

def obtener_detalle_pedido_por_id(session: Session, id_detalle_pedido: int) -> DetallePedido | None:
    return session.get(DetallePedido, id_detalle_pedido)

def actualizar_detalle_pedido(session: Session, id_detalle_pedido: int, detalle_in: DetallePedidoUpdate) -> DetallePedido | None:
    db_detalle = session.get(DetallePedido, id_detalle_pedido)
    if not db_detalle:
        return None
    
    datos_actualizacion = detalle_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(db_detalle, key, value)
        
    session.add(db_detalle)
    session.commit()
    session.refresh(db_detalle)
    return db_detalle

def eliminar_detalle_pedido(session: Session, id_detalle_pedido: int) -> bool:
    db_detalle = session.get(DetallePedido, id_detalle_pedido)
    if not db_detalle:
        return False
        
    session.delete(db_detalle)
    session.commit()
    return True