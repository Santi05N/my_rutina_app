import reflex as rx
from .vista_rutina import vista_rutina
from ..components.modal_elementos import modal_elementos
from .vista_lista_rutinas import vista_lista_rutinas
from ..states.rutina_state import RutinaState
from ..states.lista_rutinas_state import ListaRutinasState

def general_rutinas() -> rx.Component:

    return rx.box(
        rx.match(
            ListaRutinasState.vista_actual,
            ("lista", vista_lista_rutinas()),
            ("rutina", vista_rutina()),
        ),
        modal_elementos(),
        width="100%",
        padding_bottom="84px",
        on_mount=ListaRutinasState.get_rutinas,
        )