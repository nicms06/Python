from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import date

router = APIRouter(prefix="/tareas", tags=["Tareas"])

class Tarea(BaseModel):
    id: int
    nombre: str
    descripcion: str
    fecha_inicio: date
    fecha_fin: date

lista_tareas = [
    Tarea(
        id=1,
        nombre="Rediseño del sitio web",
        descripcion="Actualizar la interfaz de usuario con la nueva paleta de colores y componentes interactivos.",
        fecha_inicio="2026-03-01",
        fecha_fin="2026-03-15"
    ),
    Tarea(
        id=2,
        nombre="Migración de base de datos",
        descripcion="Trasladar las tablas de usuarios y pedidos del servidor local a la arquitectura en la nube.",
        fecha_inicio="2026-03-10",
        fecha_fin="2026-03-20"
    ),
    Tarea(
        id=3,
        nombre="Integración de pasarela de pagos",
        descripcion="Configurar los webhooks y probar los pagos en entorno de sandbox para tarjetas de crédito.",
        fecha_inicio="2026-03-18",
        fecha_fin="2026-03-28"
    ),
    Tarea(
        id=4,
        nombre="Auditoría de seguridad",
        descripcion="Realizar análisis de vulnerabilidades y pruebas de penetración en los endpoints principales de la API.",
        fecha_inicio="2026-04-01",
        fecha_fin="2026-04-07"
    ),
    Tarea(
        id=5,
        nombre="Documentación técnica",
        descripcion="Escribir la guía de integración para desarrolladores externos y documentar los modelos de Pydantic.",
        fecha_inicio="2026-04-05",
        fecha_fin="2026-04-12"
    ),
    Tarea(
        id=6,
        nombre="Campaña de lanzamiento",
        descripcion="Coordinar publicaciones en redes sociales y enviar el boletín informativo a los usuarios registrados.",
        fecha_inicio="2026-04-15",
        fecha_fin="2026-04-22"
    )
]

@router.get("/")
def obtener_tareas():
    return lista_tareas

@router.get("/{id}")
def obtener_tarea(id:int):
    for tarea in lista_tareas:
        if tarea.id == id:
            return tarea
    
    raise HTTPException(
        status_code=404,
        detail="Tarea no encontrada"
    )
    
@router.post("/", status_code=201, response_model=Tarea)
def crear_tarea(tarea: Tarea):
    siguiente_id = max(
        (t.id for t in lista_tareas),
        default=0
    ) + 1
    
    nueva_tarea = Tarea(
        id = siguiente_id,
        nombre = tarea.nombre,
        descripcion = tarea.descripcion,
        fecha_inicio= tarea.fecha_inicio,
        fecha_fin = tarea.fecha_fin
    )
    
    lista_tareas.append(nueva_tarea)
    
    return nueva_tarea


@router.put("/{id}", response_model=Tarea)
def modificar_tarea(id: int, datos_tarea: Tarea):
    for posicion, t in enumerate(lista_tareas):
        if t.id == id:
            datos_tarea.id = id
            lista_tareas[posicion] = datos_tarea
            return datos_tarea

    raise HTTPException(
        status_code=404, detail="Tarea no encontrada"
        )

@router.delete("/{id}")
def elminar_tarea(id: int):

    for posicion, tarea in enumerate(lista_tareas):

        if tarea.id == id:

            lista_tareas.pop(posicion)

            return {}

    raise HTTPException(
        status_code=404,
        detail="Tarea no encontrada"
    )