from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel
from app.esquemas.detalle_pedido import DetallePedidoCreate, DetallePedidoRead

class PedidoBase(BaseModel):
    tipo_pago: str
    estado_pedido: str
    id_usuarios: int

class PedidoCreate(PedidoBase):
    detalles: List[DetallePedidoCreate]

class PedidoUpdate(BaseModel):
    tipo_pago: Optional[str] = None
    estado_pedido: Optional[str] = None
    id_usuarios: Optional[str] = None

class PedidoRead(PedidoBase):
    id_pedido: int
    fecha: datetime
    precio: float  # Se muestra en la lectura ya que la base de datos o el servicio lo calcula
    detalles: List[DetallePedidoRead] = []

    class Config:
        from_attributes = True