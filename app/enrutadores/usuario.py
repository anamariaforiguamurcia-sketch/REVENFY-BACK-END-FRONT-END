from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.conexion_bd import obtener_sesion

from app.esquemas.usuario import (
    UsuarioActualizar,
    UsuarioCrear,
    UsuarioRespuesta,
)

from app.servicios.usuario_service import (
    actualizar_usuario,
    crear_usuario,
    eliminar_usuario,
    listar_usuarios,
    obtener_usuario,
)


# ==========================================================
# Configuración del router
# ==========================================================

router = APIRouter(
    tags=["Usuarios"]
)

Sesion = Annotated[Session, Depends(obtener_sesion)]


# ==========================================================
# Consultar todos los usuarios
# ==========================================================

@router.get(
    "/",
    response_model=list[UsuarioRespuesta]
)
def consultar_usuarios(
    sesion: Sesion
):
    """
    Obtiene la lista de todos los usuarios registrados.
    """

    return listar_usuarios(sesion)


# ==========================================================
# Consultar usuario por ID
# ==========================================================

@router.get(
    "/{id_usuario}",
    response_model=UsuarioRespuesta
)
def consultar_usuario(
    id_usuario: int,
    sesion: Sesion
):
    """
    Obtiene un usuario según su identificador.
    """

    usuario = obtener_usuario(id_usuario, sesion)

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado."
        )

    return usuario


# ==========================================================
# Registrar usuario
# ==========================================================

@router.post(
    "/",
    response_model=UsuarioRespuesta,
    status_code=status.HTTP_201_CREATED
)
def registrar_usuario(
    datos: UsuarioCrear,
    sesion: Sesion
):
    """
    Registra un nuevo usuario.
    """

    return crear_usuario(datos, sesion)


# ==========================================================
# Actualizar usuario
# ==========================================================

@router.put(
    "/{id_usuario}",
    response_model=UsuarioRespuesta
)
def editar_usuario(
    id_usuario: int,
    datos: UsuarioActualizar,
    sesion: Sesion
):
    """
    Actualiza la información de un usuario.
    """

    usuario = actualizar_usuario(
        id_usuario,
        datos,
        sesion
    )

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado."
        )

    return usuario


# ==========================================================
# Eliminar usuario
# ==========================================================

@router.delete(
    "/{id_usuario}"
)
def borrar_usuario(
    id_usuario: int,
    sesion: Sesion
):
    """
    Elimina un usuario.
    """

    eliminado = eliminar_usuario(
        id_usuario,
        sesion
    )

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado."
        )

    return {
        "mensaje": "Usuario eliminado correctamente."
    }