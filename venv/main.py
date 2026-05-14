from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Base de datos temporal
productos = []

# Modelo
class Producto(BaseModel):
    id: int
    nombre: str
    precio: float

# GET - obtener productos
@app.get("/productos")
def obtener_productos():
    return productos

# POST - agregar producto
@app.post("/productos")
def agregar_producto(producto: Producto):
    productos.append(producto)
    return {"mensaje": "Producto agregado"}

# PUT - actualizar producto
@app.put("/productos/{producto_id}")
def actualizar_producto(producto_id: int, producto_actualizado: Producto):

    for index, producto in enumerate(productos):
        if producto.id == producto_id:
            productos[index] = producto_actualizado
            return {"mensaje": "Producto actualizado"}

    return {"error": "Producto no encontrado"}

# DELETE - eliminar producto
@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int):

    for producto in productos:
        if producto.id == producto_id:
            productos.remove(producto)
            return {"mensaje": "Producto eliminado"}

    return {"error": "Producto no encontrado"}