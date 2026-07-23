from sqlmodel import Session, select

from app.esquemas.categoria import (
    CategoriaActualizar,
    CategoriaCrear,
)
from app.modelos.categoria import Categoria


# ==========================================================
# CONSULTAS (READ)
# ==========================================================

def listar_categorias(
    sesion: Session
) -> list[Categoria]:
    """
    Obtiene todas las categorías registradas.
    """

    return sesion.exec(
        select(Categoria)
    ).all()


def obtener_categoria(
    id_categoria: int,
    sesion: Session
) -> Categoria | None:
    """
    Busca una categoría por su identificador.
    """

    return sesion.get(
        Categoria,
        id_categoria
    )


# ==========================================================
# REGISTRO (CREATE)
# ==========================================================

def crear_categoria(
    datos: CategoriaCrear,
    sesion: Session
) -> Categoria:
    """
    Registra una nueva categoría.
    """

    nueva_categoria = Categoria.model_validate(
        datos
    )

    sesion.add(nueva_categoria)
    sesion.commit()
    sesion.refresh(nueva_categoria)

    return nueva_categoria


# ==========================================================
# ACTUALIZACIÓN (UPDATE)
# ==========================================================

def actualizar_categoria(
    id_categoria: int,
    datos: CategoriaActualizar,
    sesion: Session
) -> Categoria | None:
    """
    Actualiza la información de una categoría.
    """

    categoria = obtener_categoria(
        id_categoria,
        sesion
    )

    if categoria is None:
        return None

    cambios = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in cambios.items():
        setattr(
            categoria,
            campo,
            valor
        )

    sesion.add(categoria)
    sesion.commit()
    sesion.refresh(categoria)

    return categoria


# ==========================================================
# ELIMINACIÓN (DELETE)
# ==========================================================

def eliminar_categoria(
    id_categoria: int,
    sesion: Session
) -> bool:
    """
    Elimina una categoría por su identificador.
    """

    categoria = obtener_categoria(
        id_categoria,
        sesion
    )

    if categoria is None:
        return False

    sesion.delete(categoria)
    sesion.commit()

    return True