from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date

app = FastAPI()

class ContactoCreate(BaseModel):
    nombre: str
    apellidos: str
    fecha_nacimiento: date

class Contacto(ContactoCreate):
    id: int
    
lista_usuarios = []
    
def buscar_usuario(id:int):
    for user in lista_usuarios:
        if user.id == id:
            return user
    
    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )
    
# GET que devuelve todos los usuarios
@app.get("/users")
def obtener_usuarios():
    return lista_usuarios

#GET que devuelve un usuario por su id
@app.get("/users/{id}")
def obtener_usuario_por_id(id : int):
    return buscar_usuario(id)

#GET que busca un usuario por nombre y edad
@app.get("/buscar")
def buscar(nombre: str):
    return{
        "nombre_buscado": nombre,
    }
    
#POST
@app.post("/users", status_code=201, response_model=Contacto)
def crear_usuario(contacto: ContactoCreate):
    
    siguiente_id = max(
            (u.id for u in lista_usuarios),
            default=0
        ) + 1
    
    nuevo_contacto = Contacto(
        id = siguiente_id,
        nombre = contacto.nombre,
        apellidos= contacto.apellidos,
        fecha_nacimiento= contacto.fecha_nacimiento
    )
    
    lista_usuarios.append(nuevo_contacto)
    
    return nuevo_contacto
    