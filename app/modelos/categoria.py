from __future__ import annotations

from typing import Optional

from sqlmodel import Field, Relationship, SQLModel


class Categoria(SQLModel, table=True):
    """
    Modelo que representa una categoría para clasificar los productos.
    """

    __tablename__ = "categorias"

    # ==========================================================
    # Identificador
    # ==========================================================

    id_categoria: Optional[int] = Field(
        default=None,
        primary_key=True
    )

    # ==========================================================
    # Información de la categoría
    # ==========================================================

    nombre: str = Field(
        max_length=100,
        unique=True,
        index=True
    )

    descripcion: Optional[str] = Field(
        default=None,
        max_length=255
    )

    icono_categoria: Optional[str] = Field(
        default=None,
        description="URL o nombre del icono de la categoría."
    )

    # ==========================================================
    # Relaciones
    # ==========================================================

    productos: list["Producto"] = Relationship(
        back_populates="categoria"
    )