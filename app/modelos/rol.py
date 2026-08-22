from sqlmodel import SQLModel, Field
from typing import Optional

class Rol(SQLModel, table=True):
    __tablename__ = "rol"
    
    id_rol: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    descripcion: Optional[str] = None
    tipo_rol: str