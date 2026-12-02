from pydantic import BaseModel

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
