from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlmodel import Field, Relationship, SQLModel


# ==========================================================
# Enumeración
# ==========================================================

class EstadoPedido(str, Enum):
    ENTREGADO = "Entregado"
    SIN_ENTREGAR = "Sin entregar"


# ==========================================================
# Modelo Pedido
# ==========================================================

class Pedido(SQLModel, table=True):
    """
    Modelo que representa un pedido realizado sobre un producto.
    """

    __tablename__ = "pedidos"

    # ==========================================================
    # Identificador
    # ==========================================================

    id_pedido: Optional[int] = Field(
        default=None,
        primary_key=True
    )

    # ==========================================================
    # Información del pedido
    # ==========================================================

    fecha: datetime = Field(
        default_factory=datetime.now
    )

    estado_pedido: EstadoPedido = Field(
        default=EstadoPedido.SIN_ENTREGAR
    )

    # ==========================================================
    # Llaves foráneas
    # ==========================================================

    id_usuario: int = Field(
        foreign_key="usuarios.id_usuario"
    )

    id_producto: int = Field(
        foreign_key="productos.id_producto"
    )

    # ==========================================================
    # Relaciones
    # ==========================================================

    usuario: Optional["Usuario"] = Relationship(
        back_populates="pedidos"
    )

    producto: Optional["Producto"] = Relationship(
        back_populates="pedidos"
    )