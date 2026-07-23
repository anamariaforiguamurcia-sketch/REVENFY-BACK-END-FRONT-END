from sqlmodel import Session, select

from app.esquemas.producto import (
    ProductoActualizar,
    ProductoCrear
)
from app.modelos.producto import Producto


# ==========================================================
# CONSULTAS (READ)
# ==========================================================

def listar_productos(
    sesion: Session
) -> list[Producto]:
    """
    Obtiene todos los productos registrados.
    """

    return sesion.exec(
        select(Producto)
    ).all()


def obtener_producto(
    id_producto: int,
    sesion: Session
) -> Producto | None:
    """
    Busca un producto por su identificador.
    """

    return sesion.get(
        Producto,
        id_producto
    )


def listar_productos_usuario(
    id_usuario: int,
    sesion: Session
) -> list[Producto]:
    """
    Obtiene todos los productos publicados por un usuario.
    """

    consulta = select(Producto).where(
        Producto.id_usuario == id_usuario
    )

    return sesion.exec(
        consulta
    ).all()


# ==========================================================
# REGISTRO (CREATE)
# ==========================================================

def crear_producto(
    datos: ProductoCrear,
    sesion: Session
) -> Producto:
    """
    Registra un nuevo producto.
    """

    nuevo_producto = Producto.model_validate(
        datos
    )

    sesion.add(nuevo_producto)
    sesion.commit()
    sesion.refresh(nuevo_producto)

    return nuevo_producto


# ==========================================================
# ACTUALIZACIÓN (UPDATE)
# ==========================================================

def actualizar_producto(
    id_producto: int,
    datos: ProductoActualizar,
    sesion: Session
) -> Producto | None:
    """
    Actualiza la información de un producto.
    """

    producto = obtener_producto(
        id_producto,
        sesion
    )

    if producto is None:
        return None

    cambios = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in cambios.items():
        setattr(
            producto,
            campo,
            valor
        )

    sesion.add(producto)
    sesion.commit()
    sesion.refresh(producto)

    return producto


# ==========================================================
# ELIMINACIÓN (DELETE)
# ==========================================================

def eliminar_producto(
    id_producto: int,
    sesion: Session
) -> bool:
    """
    Elimina un producto por su identificador.
    """

    producto = obtener_producto(
        id_producto,
        sesion
    )

    if producto is None:
        return False

    sesion.delete(producto)
    sesion.commit()

    return True