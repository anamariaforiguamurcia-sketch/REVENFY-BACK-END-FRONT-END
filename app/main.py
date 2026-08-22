from fastapi import FastAPI
from app.conexion_bd import crear_tablas
from app.enrutadores import rol, usuario, producto, pedido, pais_origen, categoria, red_social, detalle_pedido

app = FastAPI(
    title="Revenfy API",
    description="API para la plataforma de compra y venta de artículos de segunda mano",
    version="1.0.0"
)

@app.on_event("startup")
def on_startup():
    crear_tablas()

# Incluir todos los routers
app.include_router(rol.router)
app.include_router(usuario.router)
app.include_router(producto.router)
app.include_router(pedido.router)
app.include_router(pais_origen.router)
app.include_router(categoria.router)
app.include_router(red_social.router)
app.include_router(detalle_pedido.router)

@app.get("/")
def leer_raiz():
    return {"mensaje": "¡Bienvenido a la API de Revenfy!", "estado": "Conectado a PostgreSQL y funcionando correctamente"}