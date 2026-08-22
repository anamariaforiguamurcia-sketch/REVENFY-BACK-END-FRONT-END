from sqlmodel import Session, select
from app.modelos.categoria import Categoria
from app.esquemas.categoria import CategoriaCreate, CategoriaUpdate

def crear_categoria(session: Session, categoria_in: CategoriaCreate) -> Categoria:
    db_categoria = Categoria.model_validate(categoria_in)
    session.add(db_categoria)
    session.commit()
    session.refresh(db_categoria)
    return db_categoria

def obtener_categorias(session: Session):
    return session.exec(select(Categoria)).all()

def obtener_categoria_por_id(session: Session, id_categoria: int) -> Categoria | None:
    return session.get(Categoria, id_categoria)

def actualizar_categoria(session: Session, id_categoria: int, categoria_in: CategoriaUpdate) -> Categoria | None:
    db_categoria = session.get(Categoria, id_categoria)
    if not db_categoria:
        return None
    
    datos_actualizacion = categoria_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(db_categoria, key, value)
        
    session.add(db_categoria)
    session.commit()
    session.refresh(db_categoria)
    return db_categoria

def eliminar_categoria(session: Session, id_categoria: int) -> bool:
    db_categoria = session.get(Categoria, id_categoria)
    if not db_categoria:
        return False
        
    session.delete(db_categoria)
    session.commit()
    return True