import reflex as rx
from ..models import RegistroEjercicio
from ..states.ejercicios_state import EjerciciosState


def _fila_fecha_ejercicio(reg: RegistroEjercicio) -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.text(
                reg.fecha,
                size="4",
                weight="bold",
                # color=...,
            ),
            rx.text(
                f"Dificultad: {reg.dificultad} - Horizontal: {reg.horizontal} - #Elementos: {reg.elementos} - ToF: {reg.tof}",
                size="2",
                # color=...,
            ),
            spacing="1",
            align="start",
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
        border="1px solid",
        # border_color=...,
        # background=...,
        cursor="pointer",
        on_click=lambda: EjerciciosState.abrir_ejercicio_individual(reg.id),
    )


def vista_ejercicios() -> rx.Component:
    titulo_tipo = rx.cond(
        EjerciciosState.tipo_activo,
        EjerciciosState.tipo_activo.nombre,
        "Tipo de ejercicio",
    )

    return rx.vstack(
        rx.hstack(
            rx.button(
                rx.icon("arrow-left", size=16),
                rx.text("Atras"),
                on_click=EjerciciosState.atras_desde_lista_fechas,
                cursor="pointer",
                # color_scheme=...,
                # variant=...,
            ),
            rx.spacer(),
            spacing="2",
        ),
        rx.heading(
            titulo_tipo,
            size="6",
            align="center",
            width="100%",
            # color=...,
        ),
        rx.hstack(
            rx.input(
                value=EjerciciosState.nueva_fecha,
                on_change=EjerciciosState.set_nueva_fecha,
                placeholder="Fecha (ej. 2026-12-03)...",
                width="100%",
                # color_scheme=...,
            ),
            rx.button(
                "Agregar",
                on_click=EjerciciosState.agregar_registro_fecha,
                cursor="pointer",
                # color_scheme=...,
            ),
            width="100%",
            spacing="2",
        ),
        rx.box(
            rx.vstack(
                rx.foreach(
                    EjerciciosState.registros_tipo_activo,
                    _fila_fecha_ejercicio,
                ),
                spacing="3",
                width="100%",
            ),
            flex="1",
            width="100%",
            overflow_y="auto",
            padding="12px",
            border_radius="16px",
            border="1px solid",
            # border_color=...,
            # background=...,
        ),
        flex="1",
        width="100%",
        padding="16px",
        spacing="4",
        # background=...,
    )