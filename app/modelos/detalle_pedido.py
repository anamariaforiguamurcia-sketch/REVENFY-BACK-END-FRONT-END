from sqlmodel import SQLModel, Field
from typing import Optional

class DetallePedido(SQLModel, table=True):
    __tablename__ = "detalle_pedido"
    
    id_detalle_pedido: Optional[int] = Field(default=None, primary_key=True)
    cantidad: int
    subtotal: float
    
    # Llaves foráneas
    id_pedido: int = Field(foreign_key="pedido.id_pedido")
    id_productos: int = Field(foreign_key="producto.id_productos")