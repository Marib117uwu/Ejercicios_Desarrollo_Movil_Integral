from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class EstudianteBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    edad: int = Field(..., gt=0, lt=120)
    carrera: str = Field(..., min_length=2, max_length=100)
    promedio: float = Field(..., ge=0, le=100)

class EstudianteCreate(EstudianteBase):
    pass

class EstudianteUpdate(BaseModel):
    nombre: Optional[str]
    edad: Optional[int]
    carrera: Optional[str]
    promedio: Optional[float]

class EstudianteResponse(EstudianteBase):
    id: int
    fecha_registro: datetime
