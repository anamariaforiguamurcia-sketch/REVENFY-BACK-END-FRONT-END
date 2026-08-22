from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class Producto(SQLModel, table=True):
    __tablename__ = "producto"
    
    id_productos: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    imagenes_productos: Optional[str] = None
    condicion_producto: str
    estado_producto: str
    cantidad: int
    fecha_publicacion: datetime = Field(default_factory=datetime.utcnow)
    
    # Llaves foráneas
    id_categoria: int = Field(foreign_key="categoria.id_categoria")
    id_pais_origen: int = Field(foreign_key="pais_origen.id_pais_origen")