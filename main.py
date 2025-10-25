from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import EstudianteCreate, EstudianteUpdate, EstudianteResponse
from database import get_db_connection
from typing import List

app = FastAPI(title="API de Estudiantes", version="1.0")
docs_url="/swagger"  # Ahora Swagger estará en /swagger
redoc_url="/redoc"    # ReDoc sigue en /redoc

# Middleware CORS (permite conectar con tu app Android)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción cambia esto
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API de Estudiantes funcionando correctamente"}

# Crear un estudiante
@app.post("/estudiantes/", response_model=EstudianteResponse)
def crear_estudiante(estudiante: EstudianteCreate):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO estudiantes (nombre, edad, carrera, promedio)
        VALUES (%s, %s, %s, %s)
        RETURNING id, nombre, edad, carrera, promedio, fecha_registro
    """, (estudiante.nombre, estudiante.edad, estudiante.carrera, estudiante.promedio))
    nuevo = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return nuevo

# Obtener todos los estudiantes
@app.get("/estudiantes/", response_model=List[EstudianteResponse])
def obtener_estudiantes():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM estudiantes ORDER BY id ASC;")
    estudiantes = cur.fetchall()
    cur.close()
    conn.close()
    return estudiantes

# Obtener estudiante por ID
@app.get("/estudiantes/{id}", response_model=EstudianteResponse)
def obtener_estudiante(id: int):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM estudiantes WHERE id = %s;", (id,))
    estudiante = cur.fetchone()
    cur.close()
    conn.close()
    if not estudiante:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return estudiante

# Actualizar estudiante
@app.put("/estudiantes/{id}", response_model=EstudianteResponse)
def actualizar_estudiante(id: int, estudiante: EstudianteUpdate):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE estudiantes SET
        nombre = COALESCE(%s, nombre),
        edad = COALESCE(%s, edad),
        carrera = COALESCE(%s, carrera),
        promedio = COALESCE(%s, promedio)
        WHERE id = %s
        RETURNING id, nombre, edad, carrera, promedio, fecha_registro;
    """, (estudiante.nombre, estudiante.edad, estudiante.carrera, estudiante.promedio, id))
    actualizado = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if not actualizado:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return actualizado

# Eliminar estudiante
@app.delete("/estudiantes/{id}")
def eliminar_estudiante(id: int):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM estudiantes WHERE id = %s RETURNING id;", (id,))
    eliminado = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if not eliminado:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return {"message": f"Estudiante {id} eliminado correctamente"}
