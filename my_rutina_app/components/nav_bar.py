import reflex as rx
from ..states.nav_state import NavState


def navbar_rutinas() -> rx.Component:
    return rx.hstack(
        rx.button(            
            rx.icon("Home"),         
            on_click=NavState.ir_a_inicio,
            variant=rx.cond(NavState.vista_actual == "inicio", "solid", "soft"),
            border_radius="full",
            cursor="pointer",
        ),
        rx.button(
            rx.icon("clipboard_pen"),
            on_click=NavState.ir_a_rutina,
            variant=rx.cond(NavState.vista_actual == "rutina", "solid", "soft"),
            border_radius="full",
            cursor="pointer",
        ),
        # Agregar botones (Inicio, vista de rutinas, calendario, )
        position="fixed",
        bottom="16px",
        left="50%",
        transform="translateX(-50%)",
        z_index="40",
        bg="white",
        padding="6px 10px",
        border_radius="full",
        border="1px solid #e2e8f0",
        box_shadow="0 8px 24px rgba(0, 0, 0, 0.12)",
        spacing="2",
        align="center",
        width="fit-content",
        height="10vh",
        max_width="92vw",
    )