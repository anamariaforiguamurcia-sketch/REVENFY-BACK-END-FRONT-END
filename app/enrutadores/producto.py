from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.conexion_bd import obtener_sesion

from app.esquemas.producto import (
    ProductoCrear,
    ProductoActualizar,
    ProductoRespuesta
)

from app.servicios.producto_service import (
    listar_productos,
    obtener_producto,
    listar_productos_usuario,
    crear_producto,
    actualizar_producto,
    eliminar_producto
)

# ==========================================================
# Configuración del router
# ==========================================================

router = APIRouter(
    tags=["Productos"]
)

Sesion = Annotated[
    Session,
    Depends(obtener_sesion)
]

# ==========================================================
# CONSULTAS (READ)
# ==========================================================

@router.get(
    "/",
    response_model=list[ProductoRespuesta]
)
def consultar_productos(
    sesion: Sesion
):
    """
    Obtiene el listado de todos los productos.
    """

    return listar_productos(sesion)


@router.get(
    "/{id_producto}",
    response_model=ProductoRespuesta
)
def consultar_producto(
    id_producto: int,
    sesion: Sesion
):
    """
    Obtiene un producto por su identificador.
    """

    producto = obtener_producto(
        id_producto,
        sesion
    )

    if producto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado."
        )

    return producto


@router.get(
    "/usuario/{id_usuario}",
    response_model=list[ProductoRespuesta]
)
def consultar_productos_usuario(
    id_usuario: int,
    sesion: Sesion
):
    """
    Obtiene todos los productos publicados por un usuario.
    """

    return listar_productos_usuario(
        id_usuario,
        sesion
    )

# ==========================================================
# REGISTRO (CREATE)
# ==========================================================

@router.post(
    "/",
    response_model=ProductoRespuesta,
    status_code=status.HTTP_201_CREATED
)
def registrar_producto(
    datos: ProductoCrear,
    sesion: Sesion
):
    """
    Registra un nuevo producto.
    """

    return crear_producto(
        datos,
        sesion
    )

# ==========================================================
# ACTUALIZACIÓN (UPDATE)
# ==========================================================

@router.put(
    "/{id_producto}",
    response_model=ProductoRespuesta
)
def editar_producto(
    id_producto: int,
    datos: ProductoActualizar,
    sesion: Sesion
):
    """
    Actualiza la información de un producto.
    """

    producto = actualizar_producto(
        id_producto,
        datos,
        sesion
    )

    if producto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado."
        )

    return producto

# ==========================================================
# ELIMINACIÓN (DELETE)
# ==========================================================

@router.delete(
    "/{id_producto}",
    status_code=status.HTTP_200_OK
)
def borrar_producto(
    id_producto: int,
    sesion: Sesion
):
    """
    Elimina un producto por su identificador.
    """

    eliminado = eliminar_producto(
        id_producto,
        sesion
    )

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado."
        )

    return {
        "mensaje": "Producto eliminado correctamente."
    }