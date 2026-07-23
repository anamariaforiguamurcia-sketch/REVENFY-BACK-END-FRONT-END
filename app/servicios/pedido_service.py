from sqlmodel import Session, select

from app.esquemas.pedido import (
    PedidoActualizar,
    PedidoCrear,
)
from app.modelos.pedido import Pedido


# ==========================================================
# CONSULTAS (READ)
# ==========================================================

def listar_pedidos(
    sesion: Session
) -> list[Pedido]:
    """
    Obtiene todos los pedidos registrados.
    """

    return sesion.exec(
        select(Pedido)
    ).all()


def obtener_pedido(
    id_pedido: int,
    sesion: Session
) -> Pedido | None:
    """
    Busca un pedido por su identificador.
    """

    return sesion.get(
        Pedido,
        id_pedido
    )


def listar_pedidos_usuario(
    id_usuario: int,
    sesion: Session
) -> list[Pedido]:
    """
    Obtiene todos los pedidos realizados por un usuario.
    """

    consulta = select(Pedido).where(
        Pedido.id_usuario == id_usuario
    )

    return sesion.exec(
        consulta
    ).all()


# ==========================================================
# REGISTRO (CREATE)
# ==========================================================

def crear_pedido(
    datos: PedidoCrear,
    sesion: Session
) -> Pedido:
    """
    Registra un nuevo pedido.
    """

    nuevo_pedido = Pedido.model_validate(
        datos
    )

    sesion.add(nuevo_pedido)
    sesion.commit()
    sesion.refresh(nuevo_pedido)

    return nuevo_pedido


# ==========================================================
# ACTUALIZACIÓN (UPDATE)
# ==========================================================

def actualizar_pedido(
    id_pedido: int,
    datos: PedidoActualizar,
    sesion: Session
) -> Pedido | None:
    """
    Actualiza la información de un pedido.
    """

    pedido = obtener_pedido(
        id_pedido,
        sesion
    )

    if pedido is None:
        return None

    cambios = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in cambios.items():
        setattr(
            pedido,
            campo,
            valor
        )

    sesion.add(pedido)
    sesion.commit()
    sesion.refresh(pedido)

    return pedido


# ==========================================================
# ELIMINACIÓN (DELETE)
# ==========================================================

def eliminar_pedido(
    id_pedido: int,
    sesion: Session
) -> bool:
    """
    Elimina un pedido por su identificador.
    """

    pedido = obtener_pedido(
        id_pedido,
        sesion
    )

    if pedido is None:
        return False

    sesion.delete(pedido)
    sesion.commit()

    return True