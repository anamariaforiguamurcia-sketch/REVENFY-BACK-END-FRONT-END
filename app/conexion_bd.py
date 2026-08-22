from sqlmodel import create_engine, Session, SQLModel

# Reemplaza esto temporalmente para probar si el error desaparece
DATABASE_URL = "postgresql://postgres:tu_contrasena@localhost:5432/revenfy"

engine = create_engine(DATABASE_URL, echo=True)

def crear_tablas():
    """Importa todos los modelos y crea las tablas en la base de datos de PostgreSQL"""
    from app.modelos.rol import Rol
    from app.modelos.red_social import RedSocial
    from app.modelos.usuario import Usuario
    from app.modelos.pais_origen import PaisOrigen
    from app.modelos.categoria import Categoria
    from app.modelos.producto import Producto
    from app.modelos.pedido import Pedido
    from app.modelos.detalle_pedido import DetallePedido

    SQLModel.metadata.create_all(engine)

def obtener_sesion():
    """Generador de sesiones para gestionar las consultas y transacciones con la base de datos"""
    with Session(engine) as session:
        yield session