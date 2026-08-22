from typing import Optional
from pydantic import BaseModel

class RolBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    tipo_rol: str

class RolCreate(RolBase):
    pass

class RolUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    tipo_rol: Optional[str] = None

class RolRead(RolBase):
    id_rol: int

    class Config:
        from_attributes = True