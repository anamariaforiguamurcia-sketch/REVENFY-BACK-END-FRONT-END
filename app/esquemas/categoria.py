from pydantic import BaseModel


# ==========================================================
# Esquema base
# ==========================================================

class CategoriaBase(BaseModel):
    """
    Atributos compartidos por los esquemas de Categoría.
    """

    # Información de la categoría
    nombre: str
    descripcion: str | None = None
    icono_categoria: str | None = None


# ==========================================================
# Crear categoría
# ==========================================================

class CategoriaCrear(CategoriaBase):
    """
    Datos requeridos para registrar una categoría.
    """
    pass


# ==========================================================
# Actualizar categoría
# ==========================================================

class CategoriaActualizar(BaseModel):
    """
    Datos que pueden modificarse de una categoría.
    Todos los campos son opcionales.
    """

    # Información de la categoría
    nombre: str | None = None
    descripcion: str | None = None
    icono_categoria: str | None = None


# ==========================================================
# Respuesta de la API
# ==========================================================

class CategoriaRespuesta(CategoriaBase):
    """
    Información devuelta por la API.
    """

    id_categoria: int

    class Config:
        from_attributes = True