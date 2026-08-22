from sqlmodel import Session, select
from app.modelos.producto import Producto
from app.esquemas.producto import ProductoCreate, ProductoUpdate

def crear_producto(session: Session, producto_in: ProductoCreate) -> Producto:
    db_producto = Producto.model_validate(producto_in)
    session.add(db_producto)
    session.commit()
    session.refresh(db_producto)
    return db_producto

def obtener_productos(session: Session):
    return session.exec(select(Producto)).all()

def obtener_producto_por_id(session: Session, id_productos: int) -> Producto | None:
    return session.get(Producto, id_productos)

def actualizar_producto(session: Session, id_productos: int, producto_in: ProductoUpdate) -> Producto | None:
    db_producto = session.get(Producto, id_productos)
    if not db_producto:
        return None
    
    datos_actualizacion = producto_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(db_producto, key, value)
        
    session.add(db_producto)
    session.commit()
    session.refresh(db_producto)
    return db_producto

def eliminar_producto(session: Session, id_productos: int) -> bool:
    db_producto = session.get(Producto, id_productos)
    if not db_producto:
        return False
        
    session.delete(db_producto)
    session.commit()
    return True