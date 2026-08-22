from sqlmodel import Session, select
from app.modelos.detalle_pedido import DetallePedido
from app.esquemas.detalle_pedido import DetallePedidoCreate, DetallePedidoUpdate

def obtener_detalles_pedido(session: Session):
    statement = select(DetallePedido)
    return session.exec(statement).all()

def obtener_detalle_por_id(session: Session, detalle_id: int):
    return session.get(DetallePedido, detalle_id)

def crear_detalle_pedido(session: Session, detalle_in: DetallePedidoCreate) -> DetallePedido:
    # Convertimos los datos del esquema al modelo asegurándonos de usar la estructura correcta
    db_detalle = DetallePedido.model_validate(detalle_in)
    
    session.add(db_detalle)
    session.commit()
    session.refresh(db_detalle)
    return db_detalle

def actualizar_detalle_pedido(session: Session, detalle_id: int, detalle_in: DetallePedidoUpdate):
    detalle_db = session.get(DetallePedido, detalle_id)
    if not detalle_db:
        return None
    
    # Actualizamos solo los campos enviados
    datos_actualizacion = detalle_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(detalle_db, key, value)
        
    session.add(detalle_db)
    session.commit()
    session.refresh(detalle_db)
    return detalle_db

def eliminar_detalle_pedido(session: Session, detalle_id: int):
    detalle_db = session.get(DetallePedido, detalle_id)
    if not detalle_db:
        return False
    
    session.delete(detalle_db)
    session.commit()
    return True