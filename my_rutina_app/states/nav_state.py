import reflex as rx
from ..states.rutina_state import RutinaState


class NavState(rx.State):
    vista_actual: str = "inicio"  # "lista" o "rutina"

    def ir_a_inicio(self):
        self.vista_actual = "inicio"

    def ir_a_rutina(self):
        self.vista_actual = "rutina"
