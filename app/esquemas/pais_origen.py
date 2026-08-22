from pydantic import BaseModel
from typing import Optional

class PaisOrigenBase(BaseModel):
    nombre: str

class PaisOrigenCreate(PaisOrigenBase):
    pass

# ⬇️ Agrega esta clase que es la que te está faltando
class PaisOrigenUpdate(BaseModel):
    nombre: Optional[str] = None

class PaisOrigenRead(PaisOrigenBase):
    id_pais_origen: int

    class Config:
        from_attributes = True