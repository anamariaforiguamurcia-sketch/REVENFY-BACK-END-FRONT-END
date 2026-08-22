from pydantic import BaseModel
from typing import Optional

class PaisOrigenBase(BaseModel):
    nombre: str  # <--- Debe llamarse "nombre", no "nombre_pais_origen"

class PaisOrigenCreate(PaisOrigenBase):
    pass

class PaisOrigenRead(PaisOrigenBase):
    id_pais_origen: int

    class Config:
        from_attributes = True