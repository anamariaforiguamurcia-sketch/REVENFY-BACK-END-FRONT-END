from sqlmodel import SQLModel, Field
from typing import Optional

class Categoria(SQLModel, table=True):
    __tablename__ = "categoria"
    
    id_categoria: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    descripcion: Optional[str] = None
    icono_categorias: Optional[str] = None