import reflex as rx
from ..states.elementos_state import ElementosState
from .boton_simple import boton_simple
from ..states.rutina_state import RutinaState
from ..models import Elemento

def elemento_box(item: Elemento, nombre_funcion: str, indice: int =0, repetido: bool = False) -> rx.Component:

    bg_color = rx.match(
        item.direccion,
        ('f', rx.color_mode_cond(light="#EF9A12",dark="#FDAB25")),
        ('b', rx.color_mode_cond(light="#e452fc", dark="#db0ffa")),
        rx.color_mode_cond(light="#22b2bd", dark="#05718A")
    )
    border_color = rx.match(
            item.direccion,
            ('f', rx.color_mode_cond(light="#EF9A12",dark="#FDAB25")),
            ('b', rx.color_mode_cond(light="#e452fc", dark="#db0ffa")),
            rx.color_mode_cond(light="#03b1be", dark="#05718A")
        )

    boton_match = rx.match(
        nombre_funcion,
        ("agregar", boton_simple("Agregar a rutina", "green", RutinaState.agregar_elemento(item))),
        ("borrar",
         rx.alert_dialog.root(
             rx.alert_dialog.trigger(
                boton_simple("Eliminar de rutina", "red", None)
             ),
             rx.alert_dialog.content(
                 rx.alert_dialog.title("Eliminar elemento"),
                 rx.alert_dialog.description(
                     f"Desea eliminar {item.fig} de su rutina?"
                 ),
                 rx.flex(
                    rx.alert_dialog.cancel(
                        rx.button(
                            "No",
                            on_click=RutinaState.popover_open,
                            variant="soft",
                            color_scheme="gray",
                            cursor="pointer",
                        ),
                    ),
                    rx.alert_dialog.action(
                        rx.button(
                            "Eliminar",
                            on_click=RutinaState.quitar_elemento(indice),
                            color_scheme="red",
                        ),
                    ),
                    spacing="3",
                ),

             )
         ), 
         ),
        boton_simple("Favorito", "gray", None)
    )
    
    return rx.card(
        
        rx.hstack(

            # Simbologia fig y color de fondo segun la direccion
            rx.box(
                rx.text(f"{item.fig}", size="4"),
                padding='3px',
                border_radius="4px",
                bg=bg_color,
            ),

            # Nombre del elemento
            rx.box(
                rx.text(item.nombre, weight="bold", size="1"),
                flex="1",
                min_width="0",
            ),

            # Dificultad del elemento
            rx.box(
                rx.text("Diff:", size="1"),
                rx.cond(
                    repetido,
                    rx.text(
                        "0", weight="bold", size="4"
                    ),
                    rx.text(
                        item.dificultad, weight="bold", size="4",
                    ),
                ),
                text_align="right",
            ),

            # Boton para agregar o eliminar
            boton_match,

            align="center",
            spacing="3",
            width="100%",
        ),
        
        # Tira de color a la izquierda del elemento
        border_left = f"4px solid {border_color}",
        width = "100%",
        variant="surface",
        margin="2px 2px 0 0",
        #bg_color=rx.color_mode_cond(light="white",dark="#00000090")
    )
