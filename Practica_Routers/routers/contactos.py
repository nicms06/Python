from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import date

router = APIRouter(prefix="/contactos", tags=["Contactos"])

class Contacto(BaseModel):
    id: int
    nombre: str
    apellidos: str
    fecha_cumple: date
    
lista_contactos = [
    Contacto(id=1, nombre="Nicolás", apellidos="Mingorance Sánchez", fecha_cumple=date(2006, 10, 16)),
    Contacto(id=2, nombre="Laura", apellidos="García Gómez", fecha_cumple=date(1998, 4, 3)),
    Contacto(id=3, nombre="Alejandro", apellidos="Martínez Ruiz", fecha_cumple=date(1992, 12, 25)),
    Contacto(id=4, nombre="Sofía", apellidos="Navarro Benítez", fecha_cumple=date(2001, 7, 19)),
    Contacto(id=5, nombre="Mateo", apellidos="Fernández Torres", fecha_cumple=date(1985, 1, 30)),
    Contacto(id=6, nombre="Lucía", apellidos="Romero Díaz", fecha_cumple=date(2003, 9, 12)),
    Contacto(id=7, nombre="Carlos", apellidos="Vidal Serrano", fecha_cumple=date(1995, 11, 8)),
    Contacto(id=8, nombre="Elena", apellidos="Ortega Molina", fecha_cumple=date(2000, 5, 21)),
]

@router.get("/")
def obtener_contactos():
    return lista_contactos

@router.get("/{id}")
def obtener_contacto(id:int):
    for contacto in lista_contactos:
        if contacto.id == id:
            return contacto
    
    raise HTTPException(
        status_code=404,
        detail="Contacto no encontrado"
    )
    
@router.post("/", status_code=201, response_model=Contacto)
def crear_contacto(contacto: Contacto):
    siguiente_id = max(
        (c.id for c in lista_contactos),
        default=0
    ) + 1
    
    nuevo_contacto = Contacto(
        id = siguiente_id,
        nombre = contacto.nombre,
        apellidos = contacto.apellidos,
        fecha_cumple= contacto.fecha_cumple
    )
    
    lista_contactos.append(nuevo_contacto)
    
    return nuevo_contacto


@router.put("/{id}", response_model=Contacto)
def modificar_contacto(id: int, datos_Contacto: Contacto):
    for posicion, c in enumerate(lista_contactos):
        if c.id == id:
            datos_Contacto.id = id
            lista_contactos[posicion] = datos_Contacto
            return datos_Contacto

    raise HTTPException(
        status_code=404, detail="Contacto no encontrada"
        )

@router.delete("/users/{id}")
def eliminar_contacto(id: int):

    for posicion, contacto in enumerate(lista_contactos):

        if contacto.id == id:

            lista_contactos.pop(posicion)

            return {}

    raise HTTPException(
        status_code=404,
        detail="Contacto no encontrado"
    )