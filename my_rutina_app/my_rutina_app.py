import reflex as rx
# from .pruebas.listas_mult import index, Objetos, rutina
# from .pruebas.prueba1 import index
from .components.nav_bar import floating_bottom_navbar
from .states.nav_state import NavState
from .pages.vista_general_rutinas import general_rutinas

def index() -> rx.Component:
    # return rx.box(
    #     cuadro_busqueda(),
    #     lista_elementos(),
    #     margin="10px",
    #     )
    return rx.box(
        floating_bottom_navbar(),
        rx.match(
            NavState.vista_actual,
            ("Inicio", rx.center(rx.color_mode.button())),
            ("Rutinas", general_rutinas()),
        ),
        width="100%",
        padding_bottom="84px",
        )

app = rx.App(
    theme=rx.theme(appearance='light'),
)
# app.add_page(vista_elementos, route='/v')
app.add_page(index, route='/')
