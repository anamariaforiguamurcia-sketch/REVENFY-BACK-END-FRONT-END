from sqlmodel import Session, select
from app.modelos.rol import Rol
from app.esquemas.rol import RolCreate, RolUpdate

def crear_rol(session: Session, rol_in: RolCreate) -> Rol:
    db_rol = Rol.model_validate(rol_in)
    session.add(db_rol)
    session.commit()
    session.refresh(db_rol)
    return db_rol

def obtener_rol(session: Session):
    return session.exec(select(Rol)).all()

def obtener_rol_por_id(session: Session, id_rol: int) -> Rol | None:
    return session.get(Rol, id_rol)

def actualizar_rol(session: Session, id_rol: int, rol_in: RolUpdate) -> Rol | None:
    db_rol = session.get(Rol, id_rol)
    if not db_rol:
        return None
    
    datos_actualizacion = rol_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(db_rol, key, value)
        
    session.add(db_rol)
    session.commit()
    session.refresh(db_rol)
    return db_rol

def eliminar_rol(session: Session, id_rol: int) -> bool:
    db_rol = session.get(Rol, id_rol)
    if not db_rol:
        return False
        
    session.delete(db_rol)
    session.commit()
    return True