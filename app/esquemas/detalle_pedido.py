from typing import Optional
from pydantic import BaseModel

class DetallePedidoBase(BaseModel):
    id_productos: int
    cantidad: int
    precio_unitario: float
    subtotal: Optional[float] = None

class DetallePedidoCreate(DetallePedidoBase):
    id_pedido: Optional[int] = None  # <--- Opcional aquí para que no falle al crear el pedido padre

class DetallePedidoUpdate(BaseModel):
    id_pedido: Optional[int] = None
    id_productos: Optional[int] = None
    cantidad: Optional[int] = None
    precio_unitario: Optional[float] = None
    subtotal: Optional[float] = None

class DetallePedidoRead(BaseModel):
    id_detalle_pedido: int
    id_pedido: int
    id_productos: int
    cantidad: int
    precio_unitario: float
    subtotal: Optional[float] = None

    class Config:
        from_attributes = True