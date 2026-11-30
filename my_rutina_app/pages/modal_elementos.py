import reflex as rx
from ..states.rutina_state import RutinaState
from ..components.cuadro_busqueda import cuadro_busqueda
from ..components.lista_elementos import lista_elementos

def modal_elementos() -> rx.Component:
    return rx.cond(
        RutinaState.mostrar_elementos,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.hstack(
                        rx.text("Elementos disponibles", weight="bold", size="4"),
                        rx.spacer(),
                        rx.button(
                            "Cerrar",
                            on_click=RutinaState.cerrar_elementos,
                            variant="soft",
                            color_scheme="red",
                        ),
                        align="center",
                        width="100%",
                    ),
                    cuadro_busqueda(),
                    rx.box(
                        lista_elementos(),
                        overflow_y="auto",
                        max_height="70vh",
                        width="100%",
                    ),
                    spacing="3",
                    width="100%",
                ),
                bg="white",
                padding="4px",
                border_radius="8px",
                width="95%",
                max_width="700px",
                max_height="88vh",
                overflow_y="auto",
                on_click=rx.stop_propagation,
            ),
            position="fixed",
            inset="0",
            z_index="100",
            bg="rgba(0, 0, 0, 0.5)",
            display="flex",
            align_items="center",
            justify_content="center",
            on_click=RutinaState.cerrar_elementos,
        ),
    )
