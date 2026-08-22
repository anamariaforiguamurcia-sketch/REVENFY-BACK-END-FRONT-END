from sqlmodel import SQLModel, Field
from typing import Optional

class DetallePedido(SQLModel, table=True):
    __tablename__ = "detalle_pedido"
    
    id_detalle_pedido: Optional[int] = Field(default=None, primary_key=True)
    id_pedido: Optional[int] = Field(default=None, foreign_key="pedido.id_pedido")
    id_productos: Optional[int] = Field(default=None, foreign_key="producto.id_producto")
    cantidad: int
    precio_unitario: float = Field(default=0.0)
    subtotal: float
    # En app/modelos/detalle_pedido.py
    precio_unitario: float = Field(default=0.0)
    # Llaves foráneas
    id_pedido: int = Field(foreign_key="pedido.id_pedido")
    id_productos: int = Field(foreign_key="producto.id_productos")