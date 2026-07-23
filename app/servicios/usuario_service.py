from sqlmodel import Session, select

from app.esquemas.usuario import UsuarioActualizar, UsuarioCrear
from app.modelos.usuario import Usuario


# ==========================================================
# CONSULTAS (READ)
# ==========================================================

def listar_usuarios(sesion: Session) -> list[Usuario]:
    """
    Obtiene todos los usuarios registrados.
    """
    return sesion.exec(select(Usuario)).all()


def obtener_usuario(id_usuario: int, sesion: Session) -> Usuario | None:
    """
    Busca un usuario por su ID.
    """
    return sesion.get(Usuario, id_usuario)


# ==========================================================
# REGISTRO (CREATE)
# ==========================================================

def crear_usuario(
    datos: UsuarioCrear,
    sesion: Session
) -> Usuario:
    """
    Registra un nuevo usuario.
    """

    nuevo_usuario = Usuario.model_validate(datos)

    sesion.add(nuevo_usuario)
    sesion.commit()
    sesion.refresh(nuevo_usuario)

    return nuevo_usuario


# ==========================================================
# ACTUALIZACIÓN (UPDATE)
# ==========================================================

def actualizar_usuario(
    id_usuario: int,
    datos: UsuarioActualizar,
    sesion: Session
) -> Usuario | None:
    """
    Actualiza la información de un usuario.
    """

    usuario = obtener_usuario(id_usuario, sesion)

    if usuario is None:
        return None

    cambios = datos.model_dump(exclude_unset=True)

    for campo, valor in cambios.items():
        setattr(usuario, campo, valor)

    sesion.add(usuario)
    sesion.commit()
    sesion.refresh(usuario)

    return usuario


# ==========================================================
# ELIMINACIÓN (DELETE)
# ==========================================================

def eliminar_usuario(
    id_usuario: int,
    sesion: Session
) -> bool:
    """
    Elimina un usuario por su ID.
    """

    usuario = obtener_usuario(id_usuario, sesion)

    if usuario is None:
        return False

    sesion.delete(usuario)
    sesion.commit()

    return True