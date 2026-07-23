from datetime import datetime

from pydantic import BaseModel, Field

from app.modelos.producto import (
    EstadoProducto,
    CondicionProducto
)


# ==========================================================
# Esquema base
# ==========================================================

class ProductoBase(BaseModel):
    """
    Atributos compartidos por los esquemas de Producto.
    """

    # Información del producto
    nombre: str
    descripcion: str

    precio: float = Field(gt=0)

    imagenes_producto: str | None = None

    condicion_producto: CondicionProducto

    pais_origen: str

    cantidad: int = Field(
        default=1,
        ge=1
    )

    # Relaciones
    id_usuario: int
    id_categoria: int


# ==========================================================
# Crear producto
# ==========================================================

class ProductoCrear(ProductoBase):
    """
    Datos requeridos para registrar un producto.
    """
    pass


# ==========================================================
# Actualizar producto
# ==========================================================

class ProductoActualizar(BaseModel):
    """
    Datos que pueden modificarse de un producto.
    Todos los campos son opcionales.
    """

    nombre: str | None = None

    descripcion: str | None = None

    precio: float | None = Field(
        default=None,
        gt=0
    )

    imagenes_producto: str | None = None

    estado_producto: EstadoProducto | None = None

    condicion_producto: CondicionProducto | None = None

    pais_origen: str | None = None

    cantidad: int | None = Field(
        default=None,
        ge=1
    )

    id_categoria: int | None = None


# ==========================================================
# Respuesta de la API
# ==========================================================

class ProductoRespuesta(ProductoBase):
    """
    Información devuelta por la API.
    """

    id_producto: int

    fecha_publicacion: datetime

    estado_producto: EstadoProducto

    class Config:
        from_attributes = True