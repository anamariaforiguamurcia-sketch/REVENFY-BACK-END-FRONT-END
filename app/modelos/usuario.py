from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlmodel import Field, Relationship, SQLModel


class Usuario(SQLModel, table=True):
    """
    Modelo que representa a un usuario dentro de Revenfy.

    Un usuario puede publicar varios productos y realizar múltiples pedidos.
    """

    __tablename__ = "usuarios"

    # ==========================================================
    # Identificador
    # ==========================================================

    id_usuario: Optional[int] = Field(
        default=None,
        primary_key=True
    )

    # ==========================================================
    # Información personal
    # ==========================================================

    nombre_pila: str = Field(
        max_length=100,
        nullable=False
    )

    apellidos: str = Field(
        max_length=100,
        nullable=False
    )

    correo: str = Field(
        unique=True,
        index=True,
        max_length=150
    )

    celular: str = Field(
        max_length=20
    )

    pais_nacimiento: Optional[str] = Field(
        default=None,
        max_length=80
    )

    # ==========================================================
    # Perfil
    # ==========================================================

    avatar: Optional[str] = None

    biografia: Optional[str] = Field(
        default=None,
        max_length=500
    )

    ubicacion: Optional[str] = Field(
        default=None,
        max_length=120
    )

    # ==========================================================
    # Redes sociales
    # ==========================================================

    instagram: Optional[str] = Field(
        default=None,
        max_length=100
    )

    whatsapp: Optional[str] = Field(
        default=None,
        max_length=20
    )

    # ==========================================================
    # Información del sistema
    # ==========================================================

    calificacion: float = Field(
        default=0.0,
        ge=0,
        le=5
    )

    estado: bool = Field(
        default=True
    )

    fecha_registro: datetime = Field(
        default_factory=datetime.now
    )

    # ==========================================================
    # Relaciones
    # ==========================================================

    productos: list["Producto"] = Relationship(
        back_populates="usuario"
    )

    pedidos: list["Pedido"] = Relationship(
        back_populates="usuario"
    )

    @property
    def nombre_completo(self) -> str:
        """Retorna el nombre completo del usuario."""

        return f"{self.nombre_pila} {self.apellidos}"