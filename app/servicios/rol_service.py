from sqlmodel import Session, select

from app.modelos.rol import Rol
from app.esquemas.rol import (
    RolCrear,
    RolActualizar,
)


# ==========================================================
# CONSULTAS (READ)
# ==========================================================

def listar_roles(
    sesion: Session
) -> list[Rol]:
    """
    Obtiene todos los roles registrados.
    """

    return sesion.exec(
        select(Rol)
    ).all()


def obtener_rol(
    sesion: Session,
    id_rol: int
) -> Rol | None:
    """
    Busca un rol por su ID.
    """

    return sesion.get(
        Rol,
        id_rol
    )


# ==========================================================
# CREAR (CREATE)
# ==========================================================

def crear_rol(
    sesion: Session,
    datos: RolCrear
) -> Rol:
    """
    Registra un nuevo rol.

    Valida que no exista otro rol con el mismo nombre.
    """

    rol_existente = sesion.exec(
        select(Rol).where(
            Rol.nombre == datos.nombre
        )
    ).first()

    if rol_existente:
        raise ValueError(
            "Ya existe un rol con ese nombre."
        )

    nuevo_rol = Rol.model_validate(datos)

    sesion.add(nuevo_rol)
    sesion.commit()
    sesion.refresh(nuevo_rol)

    return nuevo_rol


# ==========================================================
# ACTUALIZAR (UPDATE)
# ==========================================================

def actualizar_rol(
    sesion: Session,
    rol: Rol,
    datos: RolActualizar
) -> Rol:
    """
    Actualiza la información de un rol.
    """

    cambios = datos.model_dump(
        exclude_unset=True
    )

    # Validar nombre duplicado
    if "nombre" in cambios:

        rol_existente = sesion.exec(
            select(Rol).where(
                Rol.nombre == cambios["nombre"],
                Rol.id_rol != rol.id_rol
            )
        ).first()

        if rol_existente:
            raise ValueError(
                "Ya existe un rol con ese nombre."
            )

    rol.sqlmodel_update(cambios)

    sesion.add(rol)
    sesion.commit()
    sesion.refresh(rol)

    return rol


# ==========================================================
# ELIMINAR (DELETE)
# ==========================================================

def eliminar_rol(
    sesion: Session,
    rol: Rol
) -> None:
    """
    Elimina un rol.
    """

    sesion.delete(rol)
    sesion.commit()