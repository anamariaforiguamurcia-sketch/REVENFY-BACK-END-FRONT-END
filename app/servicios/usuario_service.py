from sqlmodel import Session, select
from app.modelos.usuario import Usuario
from app.esquemas.usuario import UsuarioCreate, UsuarioUpdate

def crear_usuario(session: Session, usuario_in: UsuarioCreate) -> Usuario:
    db_usuario = Usuario.model_validate(usuario_in)
    session.add(db_usuario)
    session.commit()
    session.refresh(db_usuario)
    return db_usuario

def obtener_usuarios(session: Session):
    return session.exec(select(Usuario)).all()

def obtener_usuario_por_id(session: Session, id_usuario: int) -> Usuario | None:
    return session.get(Usuario, id_usuario)

def actualizar_usuario(session: Session, id_usuario: int, usuario_in: UsuarioUpdate) -> Usuario | None:
    db_usuario = session.get(Usuario, id_usuario)
    if not db_usuario:
        return None
    
    datos_actualizacion = usuario_in.model_dump(exclude_unset=True)
    for key, value in datos_actualizacion.items():
        setattr(db_usuario, key, value)
        
    session.add(db_usuario)
    session.commit()
    session.refresh(db_usuario)
    return db_usuario

def eliminar_usuario(session: Session, id_usuario: int) -> bool:
    db_usuario = session.get(Usuario, id_usuario)
    if not db_usuario:
        return False
        
    session.delete(db_usuario)
    session.commit()
    return True