from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class ProductoBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    imagenes_productos: Optional[str] = None
    condicion_producto: str
    estado_producto: str
    cantidad: int
    id_categoria: int
    id_pais_origen: int

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio: Optional[float] = None
    imagenes_productos: Optional[str] = None
    condicion_producto: Optional[str] = None
    estado_producto: Optional[str] = None
    cantidad: Optional[int] = None
    id_categoria: Optional[int] = None
    id_pais_origen: Optional[int] = None

class ProductoRead(ProductoBase):
    id_productos: int
    fecha_publicacion: datetime

    class Config:
        from_attributes = True