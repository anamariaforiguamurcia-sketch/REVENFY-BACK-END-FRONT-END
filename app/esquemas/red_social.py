from typing import Optional
from pydantic import BaseModel

class RedSocialBase(BaseModel):
    nombre_red: str
    enlace: str

class RedSocialCreate(RedSocialBase):
    pass

class RedSocialUpdate(BaseModel):
    nombre_red: Optional[str] = None
    enlace: Optional[str] = None

class RedSocialRead(RedSocialBase):
    id_red: int

    class Config:
        from_attributes = True