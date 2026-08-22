from sqlmodel import Session, select
from app.modelos.pais_origen import PaisOrigen
from app.esquemas.pais_origen import PaisOrigenCreate, PaisOrigenUpdate

def crear_pais_origen(session: Session, pais_in: PaisOrigenCreate) -> PaisOrigen:
    db_pais = PaisOrigen.model_validate(pais_in)
    session.add(db_pais)
    session.commit()
    session.refresh(db_pais)
    return db_pais

def obtener_paises_origen(session: Session):
    return session.exec(select(PaisOrigen)).all()

def obtener_pais_origen_por_id(session: Session, id_pais: int) -> PaisOrigen | None:
    return session.get(PaisOrigen, id_pais)

def actualizar_pais_origen(session: Session, id_pais: int, pais_in: PaisOrigenUpdate) -> PaisOrigen | None:
    db_pais = session.get(PaisOrigen, id_pais)
    if not db_pais:
        return None
    
    datos_actualizacion = pais_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(db_pais, key, value)
        
    session.add(db_pais)
    session.commit()
    session.refresh(db_pais)
    return db_pais

def eliminar_pais_origen(session: Session, id_pais: int) -> bool:
    db_pais = session.get(PaisOrigen, id_pais)
    if not db_pais:
        return False
        
    session.delete(db_pais)
    session.commit()
    return True