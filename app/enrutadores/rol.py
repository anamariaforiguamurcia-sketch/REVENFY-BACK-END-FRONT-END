from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.conexion_bd import obtener_sesion
from app.esquemas.rol import (
    RolActualizar,
    RolCrear,
    RolRespuesta,
)
from app.servicios.rol_service import (
    actualizar_rol,
    crear_rol,
    eliminar_rol,
    listar_roles,
    obtener_rol,
)

# ==========================================================
# CONFIGURACIÓN DEL ROUTER
# ==========================================================

router = APIRouter(
    tags=["Roles"]
)

# Dependencia para obtener la sesión
SesionDep = Annotated[Session, Depends(obtener_sesion)]


# ==========================================================
# LISTAR ROLES
# ==========================================================

@router.get(
    "/",
    response_model=list[RolRespuesta],
    status_code=status.HTTP_200_OK,
    summary="Listar roles"
)
def listar(
    sesion: SesionDep
):
    """
    Obtiene todos los roles registrados.
    """

    return listar_roles(sesion)


# ==========================================================
# OBTENER ROL POR ID
# ==========================================================

@router.get(
    "/{id_rol}",
    response_model=RolRespuesta,
    status_code=status.HTTP_200_OK,
    summary="Obtener rol"
)
def obtener(
    id_rol: int,
    sesion: SesionDep
):
    """
    Obtiene un rol por su identificador.
    """

    rol = obtener_rol(
        sesion,
        id_rol
    )

    if not rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rol no encontrado."
        )

    return rol


# ==========================================================
# CREAR ROL
# ==========================================================

@router.post(
    "/",
    response_model=RolRespuesta,
    status_code=status.HTTP_201_CREATED,
    summary="Crear rol"
)
def crear(
    datos: RolCrear,
    sesion: SesionDep
):
    """
    Registra un nuevo rol.
    """

    try:
        return crear_rol(
            sesion,
            datos
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


# ==========================================================
# ACTUALIZAR ROL
# ==========================================================

@router.patch(
    "/{id_rol}",
    response_model=RolRespuesta,
    summary="Actualizar rol"
)
def actualizar(
    id_rol: int,
    datos: RolActualizar,
    sesion: SesionDep
):
    """
    Actualiza un rol existente.
    """

    rol = obtener_rol(
        sesion,
        id_rol
    )

    if not rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rol no encontrado."
        )

    try:
        return actualizar_rol(
            sesion,
            rol,
            datos
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


# ==========================================================
# ELIMINAR ROL
# ==========================================================

@router.delete(
    "/{id_rol}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar rol"
)
def eliminar(
    id_rol: int,
    sesion: SesionDep
):
    """
    Elimina un rol del sistema.
    """

    rol = obtener_rol(
        sesion,
        id_rol
    )

    if not rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rol no encontrado."
        )

    eliminar_rol(
        sesion,
        rol
    )