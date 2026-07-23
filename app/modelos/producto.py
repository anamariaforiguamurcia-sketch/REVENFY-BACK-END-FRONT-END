from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlmodel import Field, Relationship, SQLModel


# ==========================================================
# Enumeraciones
# ==========================================================

class EstadoProducto(str, Enum):
    DISPONIBLE = "Disponible"
    VENDIDO = "Vendido"
    ELIMINADO = "Eliminado"


class CondicionProducto(str, Enum):
    NUEVO = "Nuevo"
    COMO_NUEVO = "Usado - Como nuevo"
    BUEN_ESTADO = "Usado - Buen estado"
    REGULAR = "Usado - Regular"
    REPUESTOS = "Para repuestos/dañado"


# ==========================================================
# Modelo Producto
# ==========================================================

class Producto(SQLModel, table=True):

    __tablename__ = "productos"

    id_producto: Optional[int] = Field(
        default=None,
        primary_key=True
    )

    nombre: str = Field(
        max_length=150,
        index=True
    )

    descripcion: str

    precio: float = Field(
        gt=0
    )

    imagenes_producto: Optional[str] = None

    estado_producto: EstadoProducto = Field(
        default=EstadoProducto.DISPONIBLE
    )

    condicion_producto: CondicionProducto

    pais_origen: str

    fecha_publicacion: datetime = Field(
        default_factory=datetime.now
    )

    cantidad: int = Field(
        default=1,
        ge=1
    )

    id_usuario: int = Field(
        foreign_key="usuarios.id_usuario"
    )

    id_categoria: int = Field(
        foreign_key="categorias.id_categoria"
    )

    usuario: Optional["Usuario"] = Relationship(
        back_populates="productos"
    )

    categoria: Optional["Categoria"] = Relationship(
        back_populates="productos"
    )

    pedidos: list["Pedido"] = Relationship(
        back_populates="producto"
    )