from datetime import datetime

from pydantic import BaseModel

from app.modelos.pedido import EstadoPedido


# ==========================================================
# Esquema base
# ==========================================================

class PedidoBase(BaseModel):
    """
    Atributos compartidos por los esquemas de Pedido.
    """

    id_usuario: int
    id_producto: int


# ==========================================================
# Crear pedido
# ==========================================================

class PedidoCrear(PedidoBase):
    """
    Datos requeridos para registrar un pedido.
    """
    pass


# ==========================================================
# Actualizar pedido
# ==========================================================

class PedidoActualizar(BaseModel):
    """
    Datos que pueden modificarse de un pedido.
    """

    estado_pedido: EstadoPedido | None = None


# ==========================================================
# Respuesta de la API
# ==========================================================

class PedidoRespuesta(PedidoBase):
    """
    Información devuelta por la API.
    """

    id_pedido: int
    fecha: datetime
    estado_pedido: EstadoPedido

    class Config:
        from_attributes = True