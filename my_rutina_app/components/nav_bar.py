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

def nav_item(icon_tag: str, label: str) -> rx.Component:
    """Componente individual para cada botón del navbar."""
    is_active = NavState.vista_actual == label

    return rx.vstack(
        rx.icon(
            tag=icon_tag,
            size=20,
            color="white",
        ),
        rx.text(
            label,
            font_size="11px",
            font_weight=rx.cond(is_active, "600", "400"),
            color=rx.cond(is_active, "white", "rgba(255, 255, 255, 0.75)"),
            line_height="1",
        ),
        # Estilos de la píldora activa vs inactiva
        background=rx.cond(is_active, "#7C1DFA", "transparent"),
        padding_x="14px",
        padding_y="8px",
        border_radius="9999px",  # Forma de píldora completa
        spacing="1",
        align="center",
        justify="center",
        cursor="pointer",
        min_width="64px",
        transition="all 0.25s cubic-bezier(0.4, 0, 0.2, 1)",
        _hover={
            "background": rx.cond(
                is_active, "#7C1DFA", "rgba(255, 255, 255, 0.1)"
            ),
        },
        on_click=lambda: NavState.ir_a(label),
    )


def floating_bottom_navbar() -> rx.Component:
    """Barra de navegación flotante inferior."""
    # Define aquí tus 5 elementos: ("nombre_icono_lucide", "Etiqueta")
    items = [
        ("house", "Inicio"),
        ("clipboard_pen", "Rutinas"),
        ("bar-chart-2", "Ejercicios"),
        ("bell", "Alertas"),
        ("user", "Perfil"),
    ]

    return rx.box(
        rx.hstack(
            *[nav_item(icon, label) for icon, label in items],
            spacing="2",
            align="center",
            justify="between",
            padding="6px",
            # Estilo Glassmorphism oscuro similar a la imagen
            background="rgba(26, 22, 37, 0.82)",
            backdrop_filter="blur(14px)",
            border="1px solid rgba(255, 255, 255, 0.15)",
            border_radius="9999px",
            box_shadow="0 10px 30px rgba(0, 0, 0, 0.5)",
        ),
        # Posicionamiento fijo y centrado en la parte inferior
        position="fixed",
        bottom="20px",
        left="50%",
        transform="translateX(-50%)",
        z_index="1000",
        width="max-content",
        max_width="95vw",  # Evita desbordes en pantallas móviles muy estrechas
    )