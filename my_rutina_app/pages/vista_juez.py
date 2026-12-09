import reflex as rx
from ..states.juez_state import JuezState


def _cuadro_superior(valor: str, idx: int) -> rx.Component:
    es_activo = (JuezState.indice_actual == idx) & (~JuezState.completo)
    return rx.center(
        rx.text(
            rx.cond(valor != "", valor, "-"),
            size="6",
            weight="bold",
            color=rx.cond(valor != "", "inherit", "var(--gray-9)"),
        ),
        width="56px",
        height="56px",
        border_radius="10px",
        border=rx.cond(
            es_activo,
            "3px solid #2563eb",
            "1px solid var(--gray-6)",
        ),
        background_color=rx.cond(
            es_activo,
            "rgba(37, 99, 235, 0.16)",
            "var(--gray-2)",
        ),
        box_shadow=rx.cond(
            es_activo,
            "0 0 0 3px rgba(37, 99, 235, 0.25)",
            "none",
        ),
        on_click=JuezState.seleccionar_cuadro(idx),
        cursor="pointer",
        _hover={"border_color": "#3b82f6"},
        transition="all 0.15s ease",
    )


def _cuadro_numero(opcion: dict[str, str]) -> rx.Component:
    return rx.button(
        rx.text(opcion["valor"], size="7", weight="bold", color="white"),
        on_click=JuezState.seleccionar_numero(opcion["valor"]),
        background_color=opcion["color"],
        width="84px",
        height="84px",
        border_radius="12px",
        cursor="pointer",
        _hover={"opacity": "0.9", "transform": "scale(1.03)"},
        transition="all 0.12s ease",
    )


def vista_juez() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.heading("Panel de Juez", size="7"),
            # Espacio superior con 11 cuadrados
            rx.flex(
                rx.foreach(
                    JuezState.valores,
                    _cuadro_superior,
                ),
                wrap="wrap",
                justify="center",
                gap="10px",
                width="100%",
                padding="16px",
                border_radius="12px",
                border="1px solid var(--gray-5)",
                background_color="var(--gray-1)",
            ),
            # Espacio inferior: 6 cuadros de números o resultado final
            rx.cond(
                ~JuezState.completo,
                rx.vstack(
                    rx.flex(
                        rx.foreach(
                            JuezState.opciones_actuales,
                            _cuadro_numero,
                        ),
                        wrap="wrap",
                        justify="center",
                        gap="12px",
                        width="100%",
                        padding_top="8px",
                    ),
                    rx.hstack(
                        rx.button(
                            "Corregir lo anterior",
                            on_click=JuezState.corregir_anterior,
                            disabled=JuezState.indice_actual == 0,
                            variant="soft",
                            color_scheme="amber",
                            size="3",
                            cursor="pointer",
                        ),
                        rx.button(
                            "Borrar todo",
                            on_click=JuezState.reiniciar,
                            disabled=JuezState.indice_actual == 0,
                            variant="soft",
                            color_scheme="red",
                            size="3",
                            cursor="pointer",
                        ),
                        spacing="3",
                        justify="center",
                        padding_top="8px",
                    ),
                    align="center",
                    spacing="4",
                    width="100%",
                ),
                rx.vstack(
                    rx.text("Nota final", size="4", color="var(--gray-11)"),
                    rx.text(
                        JuezState.nota_final,
                        size="9",
                        weight="bold",
                        color="#2563eb",
                    ),
                    rx.hstack(
                        rx.button(
                            "Corregir lo anterior",
                            on_click=JuezState.corregir_anterior,
                            variant="soft",
                            color_scheme="amber",
                            size="3",
                            cursor="pointer",
                        ),
                        rx.button(
                            "Borrar todo",
                            on_click=JuezState.reiniciar,
                            color_scheme="red",
                            size="3",
                            cursor="pointer",
                        ),
                        spacing="4",
                        justify="center",
                        padding_top="8px",
                    ),
                    align="center",
                    spacing="3",
                    padding="20px",
                    width="100%",
                    border_radius="12px",
                    border="1px solid var(--gray-5)",
                    background_color="var(--gray-2)",
                ),
            ),
            align="center",
            spacing="6",
            width="100%",
            max_width="760px",
            padding="24px 16px",
        ),
        width="100%",
        min_height="100vh",
    )
