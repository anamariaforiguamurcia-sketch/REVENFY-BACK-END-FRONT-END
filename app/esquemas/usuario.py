from datetime import datetime

from pydantic import BaseModel, EmailStr


# ==========================================================
# Esquema base
# ==========================================================

class UsuarioBase(BaseModel):
    """
    Atributos compartidos por los esquemas de Usuario.
    """

    # Información personal
    nombre: str
    apellidos: str
    correo: EmailStr
    celular: str
    pais_nacimiento: str | None = None

    # Perfil
    avatar: str | None = None
    biografia: str | None = None
    ubicacion: str | None = None

    # Redes sociales
    instagram: str | None = None
    whatsapp: str | None = None


# ==========================================================
# Crear usuario
# ==========================================================

class UsuarioCrear(UsuarioBase):
    """
    Datos requeridos para registrar un usuario.
    """
    pass


# ==========================================================
# Actualizar usuario
# ==========================================================

class UsuarioActualizar(BaseModel):
    """
    Datos que pueden modificarse de un usuario.
    Todos los campos son opcionales.
    """

    # Información personal
    nombre_pila: str | None = None
    apellidos: str | None = None
    correo: EmailStr | None = None
    celular: str | None = None
    pais_nacimiento: str | None = None

    # Perfil
    avatar: str | None = None
    biografia: str | None = None
    ubicacion: str | None = None

    # Redes sociales
    instagram: str | None = None
    whatsapp: str | None = None

    # Sistema
    estado: bool | None = None
    calificacion: float | None = None


# ==========================================================
# Respuesta de la API
# ==========================================================

class UsuarioRespuesta(UsuarioBase):
    """
    Información devuelta por la API.
    """

    id_usuario: int

    calificacion: float

    estado: bool

    fecha_registro: datetime

    class Config:
        from_attributes = True