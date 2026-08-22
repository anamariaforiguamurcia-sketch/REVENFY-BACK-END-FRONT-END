from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List

class RedSocial(SQLModel, table=True):
    __tablename__ = "red_social"
    
    id_red_social: Optional[int] = Field(default=None, primary_key=True)
    url: str
    
    # Relación inversa opcional con usuarios
    usuarios: List["Usuario"] = Relationship(back_populates="red_social")