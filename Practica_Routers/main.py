from fastapi import FastAPI
from routers import tareas, contactos

app = FastAPI()

app.include_router(contactos.router)
app.include_router(tareas.router)

@app.get("/")
def inicio():
    return{"mensaje": "Inicio de ejercicio Tareas y Contactos"}