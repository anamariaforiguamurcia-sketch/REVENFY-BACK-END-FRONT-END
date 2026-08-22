from sqlmodel import Session, select
from app.modelos.red_social import RedSocial
from app.esquemas.red_social import RedSocialCreate, RedSocialUpdate

def crear_red_social(session: Session, red_in: RedSocialCreate) -> RedSocial:
    db_red = RedSocial.model_validate(red_in)
    session.add(db_red)
    session.commit()
    session.refresh(db_red)
    return db_red

def obtener_redes_sociales(session: Session):
    return session.exec(select(RedSocial)).all()

def obtener_red_social_por_id(session: Session, id_red_social: int) -> RedSocial | None:
    return session.get(RedSocial, id_red_social)

def actualizar_red_social(session: Session, id_red_social: int, red_in: RedSocialUpdate) -> RedSocial | None:
    db_red = session.get(RedSocial, id_red_social)
    if not db_red:
        return None
    
    datos_actualizacion = red_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(db_red, key, value)
        
    session.add(db_red)
    session.commit()
    session.refresh(db_red)
    return db_red

def eliminar_red_social(session: Session, id_red_social: int) -> bool:
    db_red = session.get(RedSocial, id_red_social)
    if not db_red:
        return False
        
    session.delete(db_red)
    session.commit()
    return True