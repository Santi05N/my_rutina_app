import reflex as rx
from ..models import TipoEjercicio
from ..states.ejercicios_state import EjerciciosState


def _fila_tipo_ejercicio(tipo: TipoEjercicio) -> rx.Component:
    return rx.hstack(
        rx.text(
            tipo.nombre,
            size="4",
            weight="medium",
            # color=...,
        ),
        rx.icon(
            "chevron-right",
            size=20,
            # color=...,
        ),
        justify="between",
        align="center",
        width="100%",
        padding="14px 16px",
        border_radius="12px",
        # border="1px solid",
        # border_color=...,
        background_color="#838f9a",
        
        cursor="pointer",
        on_click=lambda: EjerciciosState.abrir_tipo_ejercicio(tipo.id),
    )


def vista_lista_ejercicios() -> rx.Component:
    return rx.vstack(
        rx.heading(
            "Lista de ejercicios",
            size="6",
            align="center",
            width="100%",
            # color=...,
        ),
        rx.hstack(
            rx.input(
                value=EjerciciosState.nuevo_tipo_nombre,
                on_change=EjerciciosState.set_nuevo_tipo_nombre,
                placeholder="Nuevo tipo de ejercicio...",
                width="100%",
                # color_scheme=...,
            ),
            rx.button(
                "Agregar",
                on_click=EjerciciosState.agregar_tipo_ejercicio,
                cursor="pointer",
                # color_scheme=...,
            ),
            width="100%",
            spacing="2",
        ),
        rx.box(
            rx.vstack(
                rx.foreach(
                    EjerciciosState.tipos_ejercicio,
                    _fila_tipo_ejercicio,
                ),
                spacing="3",
                width="100%",
            ),
            flex="1",
            width="100%",
            overflow_y="auto",
            padding="4px",
            # border_radius="16px",
            # border="1px solid",
            # border_color=...,
            # background=...,
        ),
        flex="1",
        width="100%",
        padding="16px",
        spacing="4",
        # background=...,
    )