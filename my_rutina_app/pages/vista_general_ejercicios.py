import reflex as rx
from ..states.ejercicios_state import EjerciciosState
from .vista_ejercicio_individual import vista_ejercicio_individual
from .vista_ejercicios import vista_ejercicios
from .vista_lista_ejercicios import vista_lista_ejercicios


def general_ejercicios() -> rx.Component:
    return rx.box(
        rx.cond(
            EjerciciosState.vista_ejercicios_actual == "lista_fechas",
            vista_ejercicios(),
            rx.cond(
                EjerciciosState.vista_ejercicios_actual == "individual",
                vista_ejercicio_individual(),
                vista_lista_ejercicios(),
            ),
        ),
        width="100%",
        max_width="460px",
        margin="0 auto",
        on_mount=EjerciciosState.cargar_ejercicios,
        # background=...,
        padding_bottom="84px",
    )