from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.conexion_bd import obtener_sesion

from app.esquemas.categoria import (
    CategoriaActualizar,
    CategoriaCrear,
    CategoriaRespuesta,
)

from app.servicios.categoria_service import (
    actualizar_categoria,
    crear_categoria,
    eliminar_categoria,
    listar_categorias,
    obtener_categoria,
)


# ==========================================================
# Configuración del router
# ==========================================================

router = APIRouter(
    tags=["Categorías"]
)

Sesion = Annotated[
    Session,
    Depends(obtener_sesion)
]


# ==========================================================
# Consultar todas las categorías
# ==========================================================

@router.get(
    "/",
    response_model=list[CategoriaRespuesta]
)
def consultar_categorias(
    sesion: Sesion
):
    """
    Obtiene la lista de todas las categorías registradas.
    """

    return listar_categorias(sesion)


# ==========================================================
# Consultar categoría por ID
# ==========================================================

@router.get(
    "/{id_categoria}",
    response_model=CategoriaRespuesta
)
def consultar_categoria(
    id_categoria: int,
    sesion: Sesion
):
    """
    Obtiene una categoría según su identificador.
    """

    categoria = obtener_categoria(
        id_categoria,
        sesion
    )

    if categoria is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoría no encontrada."
        )

    return categoria


# ==========================================================
# Registrar categoría
# ==========================================================

@router.post(
    "/",
    response_model=CategoriaRespuesta,
    status_code=status.HTTP_201_CREATED
)
def registrar_categoria(
    datos: CategoriaCrear,
    sesion: Sesion
):
    """
    Registra una nueva categoría.
    """

    return crear_categoria(
        datos,
        sesion
    )


# ==========================================================
# Actualizar categoría
# ==========================================================

@router.put(
    "/{id_categoria}",
    response_model=CategoriaRespuesta
)
def editar_categoria(
    id_categoria: int,
    datos: CategoriaActualizar,
    sesion: Sesion
):
    """
    Actualiza la información de una categoría.
    """

    categoria = actualizar_categoria(
        id_categoria,
        datos,
        sesion
    )

    if categoria is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoría no encontrada."
        )

    return categoria


# ==========================================================
# Eliminar categoría
# ==========================================================

@router.delete(
    "/{id_categoria}",
    status_code=status.HTTP_200_OK
)
def borrar_categoria(
    id_categoria: int,
    sesion: Sesion
):
    """
    Elimina una categoría por su identificador.
    """

    eliminado = eliminar_categoria(
        id_categoria,
        sesion
    )

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoría no encontrada."
        )

    return {
        "mensaje": "Categoría eliminada correctamente."
    }