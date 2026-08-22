from sqlmodel import Session, select
from app.modelos.pedido import Pedido
from app.modelos.detalle_pedido import DetallePedido
from app.modelos.producto import Producto
from app.esquemas.pedido import PedidoCreate


def obtener_pedidos(session: Session):
    # Importado correctamente y usando select() para SQLModel
    statement = select(Pedido)
    return session.exec(statement).all()


def crear_pedido_con_calculo(session: Session, pedido_in: PedidoCreate) -> Pedido:
    precio_total = 0.0
    detalles_a_crear = []

    # 1. Recorremos los productos enviados en el pedido
    for detalle_in in pedido_in.detalles:
        # Buscamos el producto en la BD para obtener su precio real actual
        producto = session.get(Producto, detalle_in.id_productos)
        if not producto:
            raise ValueError(f"El producto con ID {detalle_in.id_productos} no existe")
        
        # Calculamos el subtotal de esta línea (cantidad * precio del producto)
        subtotal = detalle_in.cantidad * producto.precio
        precio_total += subtotal

        # Creamos el objeto de detalle con su subtotal calculado
        detalle = DetallePedido(
            id_productos=detalle_in.id_productos,
            cantidad=detalle_in.cantidad,
            subtotal=subtotal
        )
        detalles_a_crear.append(detalle)

    # 2. Creamos el pedido principal con el precio total calculado
    nuevo_pedido = Pedido(
        tipo_pago=pedido_in.tipo_pago,
        estado_pedido=pedido_in.estado_pedido,
        id_usuarios=pedido_in.id_usuarios,
        precio=precio_total
    )
    
    session.add(nuevo_pedido)
    session.commit()
    session.refresh(nuevo_pedido)

    # 3. Asociamos los detalles al id_pedido generado y los guardamos
    for detalle in detalles_a_crear:
        detalle.id_pedido = nuevo_pedido.id_pedido
        session.add(detalle)
    
    session.commit()
    session.refresh(nuevo_pedido)
    
    return nuevo_pedido