from sqlmodel import SQLModel, Field
from typing import Optional

class PaisOrigen(SQLModel, table=True):
    __tablename__ = "pais_origen"
    
    id_pais_origen: Optional[int] = Field(default=None, primary_key=True)
    nombre: str