from typing import Optional, List
from pydantic import BaseModel, EmailStr
from app.esquemas.red_social import RedSocialRead

class UsuarioBase(BaseModel):
    nombre: str
    apellido: str
    email: EmailStr
    telefono: Optional[str] = None
    estado_usuario: str = "Activo"
    id_rol: Optional[int] = None
    avatar: Optional[str] = None
    biografia: Optional[str] = None
    ubicacion: Optional[str] = None

class UsuarioCreate(UsuarioBase):
    pass

class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    email: Optional[EmailStr] = None
    telefono: Optional[str] = None
    estado_usuario: Optional[str] = None
    id_rol: Optional[int] = None
    avatar: Optional[str] = None
    biografia: Optional[str] = None
    ubicacion: Optional[str] = None

class UsuarioRead(UsuarioBase):
    id_usuarios: int
    redes_sociales: List[RedSocialRead] = []

    class Config:
        from_attributes = True