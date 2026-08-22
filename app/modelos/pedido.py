from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List

class Pedido(SQLModel, table=True):
    __tablename__ = "pedido"
    
    id_pedido: Optional[int] = Field(default=None, primary_key=True)
    fecha: datetime = Field(default_factory=datetime.utcnow)
    estado_pedido: str
    tipo_pago: str
    precio: float
    
    # Llave foránea
    id_usuarios: int = Field(foreign_key="usuario.id_usuarios")