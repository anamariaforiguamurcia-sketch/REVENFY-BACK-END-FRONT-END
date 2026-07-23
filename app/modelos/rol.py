from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.modelos.usuario import Usuario


class Rol(SQLModel, table=True):
    """
    Modelo que representa los roles del sistema.

    Cada rol puede estar asociado a múltiples usuarios.
    """

    __tablename__ = "roles"

    id_rol: int | None = Field(
        default=None,
        primary_key=True
    )

    nombre: str = Field(
        max_length=50,
        unique=True,
        index=True
    )

    descripcion: str = Field(
        max_length=255
    )

    usuarios: list["Usuario"] = Relationship(
        back_populates="rol"
    )