from fastapi import FastAPI

from .conexion_bd import crear_tablas
from .enrutadores.usuario import router as usuario_router
from .enrutadores.producto import router as producto_router
from .enrutadores.categoria import router as categoria_router
from .enrutadores.pedido import router as pedido_router
from .enrutadores.rol import router as rol_router

app = FastAPI(
    title="Revenfy API",
    version="1.0.0",
    lifespan=crear_tablas
)

app.include_router(
    usuario_router,
    prefix="/usuarios",
    tags=["Usuarios"]
)

app.include_router(
    producto_router,
    prefix="/productos",
    tags=["Productos"]
)

app.include_router(
    categoria_router,
    prefix="/categorias",
    tags=["Categorías"]
)

app.include_router(
    pedido_router,
    prefix="/pedidos",
    tags=["Pedidos"]
)

app.include_router(
    rol_router, 
    prefix="/roles",
    tags=["Roles"]
)

@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a Revenfy API"
    }