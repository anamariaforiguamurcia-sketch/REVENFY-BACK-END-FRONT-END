from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from app.modelos.red_social import RedSocial
from app.modelos.rol import Rol

class Usuario(SQLModel, table=True):
    __tablename__ = "usuario"
    
    id_usuarios: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    apellido: str
    avatar: Optional[str] = None
    biografia: Optional[str] = None
    ubicacion: Optional[str] = None
    email: str
    calificacion: Optional[float] = None
    estado_usuario: str
    
    # Llaves foráneas
    id_red_social: Optional[int] = Field(default=None, foreign_key="red_social.id_red_social")
    id_rol: Optional[int] = Field(default=None, foreign_key="rol.id_rol")
    
    # Relaciones opcionales para navegación
    red_social: Optional[RedSocial] = Relationship(back_populates="usuarios")
    rol: Optional[Rol] = Relationship()