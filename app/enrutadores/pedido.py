from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.conexion_bd import obtener_sesion

from app.esquemas.pedido import (
    PedidoCrear,
    PedidoActualizar,
    PedidoRespuesta
)

from app.servicios.pedido_service import (
    listar_pedidos,
    obtener_pedido,
    listar_pedidos_usuario,
    crear_pedido,
    actualizar_pedido,
    eliminar_pedido
)

router = APIRouter()

Sesion = Annotated[
    Session,
    Depends(obtener_sesion)
]


@router.get(
    "/",
    response_model=list[PedidoRespuesta]
)
def consultar_pedidos(
    sesion: Sesion
):

    return listar_pedidos(sesion)


@router.get(
    "/{id_pedido}",
    response_model=PedidoRespuesta
)
def consultar_pedido(
    id_pedido: int,
    sesion: Sesion
):

    pedido = obtener_pedido(
        id_pedido,
        sesion
    )

    if not pedido:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido no encontrado"
        )

    return pedido


@router.get(
    "/usuario/{id_usuario}",
    response_model=list[PedidoRespuesta]
)
def consultar_pedidos_usuario(
    id_usuario: int,
    sesion: Sesion
):

    return listar_pedidos_usuario(
        id_usuario,
        sesion
    )


@router.post(
    "/",
    response_model=PedidoRespuesta,
    status_code=status.HTTP_201_CREATED
)
def registrar_pedido(
    datos: PedidoCrear,
    sesion: Sesion
):

    return crear_pedido(
        datos,
        sesion
    )


@router.put(
    "/{id_pedido}",
    response_model=PedidoRespuesta
)
def editar_pedido(
    id_pedido: int,
    datos: PedidoActualizar,
    sesion: Sesion
):

    pedido = actualizar_pedido(
        id_pedido,
        datos,
        sesion
    )

    if not pedido:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido no encontrado"
        )

    return pedido


@router.delete("/{id_pedido}")
def borrar_pedido(
    id_pedido: int,
    sesion: Sesion
):

    eliminado = eliminar_pedido(
        id_pedido,
        sesion
    )

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido no encontrado"
        )

    return {
        "mensaje": "Pedido eliminado correctamente"
    }