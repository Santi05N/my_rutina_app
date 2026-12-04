import reflex as rx
from ..components.selector_rutinas import selector_rutinas

def vista_lista_rutinas() -> rx.Component:
    return rx.box(
        rx.heading("Lista de rutinas guardadas", padding="8px 0", align="center"),
        rx.divider(),
        selector_rutinas(),
        padding="16px",
    )