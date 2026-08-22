from fastapi import HTTPException
from sqlmodel import Session, select
from app.modelos.pedido import Pedido
from app.modelos.detalle_pedido import DetallePedido
from app.modelos.producto import Producto
from app.esquemas.pedido import PedidoCreate, PedidoUpdate

def crear_pedido_con_transaccion(session: Session, pedido_in: PedidoCreate) -> Pedido:
    total_pedido = 0.0
    detalles_db = []

    for item in pedido_in.detalles:
        producto = session.get(Producto, item.id_productos)
        if not producto:
            raise HTTPException(
                status_code=404, 
                detail=f"Producto con ID {item.id_productos} no encontrado"
            )
        
        if producto.cantidad < item.cantidad:
            raise HTTPException(
                status_code=400, 
                detail=f"Cantidad insuficiente para '{producto.nombre}'. Disponible: {producto.cantidad}, solicitado: {item.cantidad}"
            )
        
        # Descontar cantidad del producto
        producto.cantidad -= item.cantidad
        session.add(producto)

        # Calcular subtotal de la línea
        subtotal = producto.precio * item.cantidad
        total_pedido += subtotal

        detalles_db.append(
            DetallePedido(
                id_productos=item.id_productos,
                cantidad=item.cantidad,
                subtotal=subtotal
            )
        )

    # Crear la cabecera del pedido
    db_pedido = Pedido(
        id_usuario=pedido_in.id_usuario,
        tipo_pago=pedido_in.tipo_pago,
        precio=total_pedido,
        estado_pedido="Pendiente",
        detalles=detalles_db
    )

    session.add(db_pedido)
    session.commit()
    session.refresh(db_pedido)
    return db_pedido

def obtener_pedidos(session: Session):
    return session.exec(select(Pedido)).all()

def obtener_pedido_por_id(session: Session, id_pedido: int) -> Pedido | None:
    return session.get(Pedido, id_pedido)

def actualizar_pedido(session: Session, id_pedido: int, pedido_in: PedidoUpdate) -> Pedido | None:
    db_pedido = session.get(Pedido, id_pedido)
    if not db_pedido:
        return None
    
    datos_actualizacion = pedido_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(db_pedido, key, value)
        
    session.add(db_pedido)
    session.commit()
    session.refresh(db_pedido)
    return db_pedido

def eliminar_pedido(session: Session, id_pedido: int) -> bool:
    db_pedido = session.get(Pedido, id_pedido)
    if not db_pedido:
        return False
        
    session.delete(db_pedido)
    session.commit()
    return True