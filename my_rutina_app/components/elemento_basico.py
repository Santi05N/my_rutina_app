import reflex as rx
from ..states.elementos_state import Elemento
from .boton_simple import boton_simple

def elemento_box(item: Elemento, nombre_funcion: str) -> rx.Component:

    bg_color = rx.match(
        item.direccion,
        ('f', rx.color_mode_cond(light="#EF9A12",dark="#FDAB25")),
        ('b', rx.color_mode_cond(light=rx.color('violet',5), dark="#db0ffa")),
        rx.color_mode_cond(light="#22b2bd", dark="#0bebfb")
    )
    border_color = rx.match(
            item.direccion,
            ('f', rx.color_mode_cond(light="#EF9A12",dark="#FDAB25")),
            ('b', rx.color_mode_cond(light=rx.color('violet',5), dark="#db0ffa")),
            rx.color_mode_cond(light="#22b2bd", dark="#0bebfb")
        )

    boton_match = rx.match(
        nombre_funcion,
        ("agregar", boton_simple("Agregar a rutina", "green")),
        ("borrar", boton_simple("Eliminar de rutina", "red")),
        boton_simple("Favorito", "gray")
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
                rx.text(
                    item.dificultad, weight="bold", size="4",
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
