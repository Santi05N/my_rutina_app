import reflex as rx
from ..states.lista_rutinas_state import ListaRutinasState
from .cuadro_busqueda import cuadro_busqueda
from .lista_elementos import lista_elementos

def modal_elementos() -> rx.Component:
    return rx.cond(
        ListaRutinasState.mostrar_elementos,
        rx.box(
            rx.box(
                rx.vstack(
                    # Parte donde esta el boton de cerrar y el cuadro de busqueda
                    rx.hstack(
                        rx.heading("Elementos", weight="bold", size="4"),
                        rx.spacer(),
                        rx.button(
                            "Cerrar",
                            on_click=ListaRutinasState.cerrar_elementos,
                            variant="soft",
                            color_scheme="red",
                        ),
                        align="center",
                        width="100%",
                    ),

                    cuadro_busqueda(),
                    # Parte donde se muestran los elementos
                    rx.box(
                        lista_elementos(),
                        overflow_y="auto",
                        max_height="70vh",
                        width="100%",
                    ),
                    
                    spacing="3",
                    width="100%",
                ),

                # Estilo de la parte del encabezado, boton de cerrar y busqueda
                bg=rx.color_mode_cond(light="white", dark="black"),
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
            on_click=ListaRutinasState.cerrar_elementos,
        ),
    )
