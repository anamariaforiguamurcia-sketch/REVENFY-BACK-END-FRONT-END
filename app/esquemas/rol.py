from typing import Optional

from sqlmodel import SQLModel


class RolCrear(SQLModel):
    nombre: str
    descripcion: Optional[str] = None


class RolActualizar(SQLModel):
    nombre: str | None = None
    descripcion: str | None = None


class RolRespuesta(SQLModel):
    id_rol: int
    nombre: str
    descripcion: str

    class Config:
        from_attributes = True