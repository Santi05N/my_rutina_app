import reflex as rx


def boton_simple(texto: str, color: str, funcion) -> rx.Component:
    return rx.button(
        texto,
        color_scheme=color,
        width="80px",
        height="100%",
        on_click=funcion
    )