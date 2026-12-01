import reflex as rx
from ..states.rutina_state import RutinaState


class NavState(rx.State):
    vista_actual: str = "Inicio"  # "lista" o "rutina"

    def ir_a(self, tab_name: str):
        self.vista_actual = tab_name
