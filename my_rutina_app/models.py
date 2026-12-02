import reflex as rx

class Elemento(rx.Base):
    nombre: str
    fig: str
    posicion: str | None
    dificultad: int | float
    direccion: str | None


class Rutina(rx.Base):
    id: str
    nombre: str
    dificultad_total: int | float
    sexo: str
    elementos: list[Elemento]
