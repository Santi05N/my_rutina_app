import reflex as rx
import uuid
from my_rutina_app.models import Elemento, Rutina

class ListaRutinasState(rx.State):
    rutinas: list[Rutina]