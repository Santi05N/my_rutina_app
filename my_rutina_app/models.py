from pydantic import BaseModel, Field

class Elemento(BaseModel):
    nombre: str
    fig: str
    posicion: str | None
    dificultad: int | float
    direccion: str | None


class Rutina(BaseModel):
    id: str
    nombre: str
    dificultad: int | float
    sexo: str
    elementos: list[Elemento]


class RegistroEjercicio(BaseModel):
    id: str
    fecha: str
    elementos: int = 0
    dificultad: float = 0.0
    tof: float = 0.0
    horizontal: float = 0.0
    ejecucion: float = 0.0
    nota_final: float = 0.0
    comentarios: str = ""


class TipoEjercicio(BaseModel):
    id: str
    nombre: str
    registros: list[RegistroEjercicio] = Field(default_factory=list)