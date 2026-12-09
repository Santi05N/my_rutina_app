import reflex as rx
from ..states.ejercicios_state import EjerciciosState
from ..states.inicio_state import InicioState
from ..states.nav_state import NavState


def vista_inicio() -> rx.Component:
    saludo = rx.cond(
        InicioState.nombre_usuario_saludo != "",
        f"Bienvenido {InicioState.nombre_usuario_saludo}!",
        "Bienvenido Usuario!",
    )

    return rx.vstack(
        # Cabecera: Bienvenido Usuario! + botón tema claro/oscuro
        rx.hstack(
            rx.heading(
                saludo,
                size="6",
                # color=...,
            ),
            rx.spacer(),
            rx.color_mode.button(
                # color_scheme=...,
                # variant=...,
            ),
            align="center",
            width="100%",
            padding="4px",
        ),
        # Contenedor principal de tarjetas
        rx.box(
            rx.grid(
                # 1. Calcular Notas (vista futura en InicioState)
                rx.box(
                    rx.center(
                        rx.text(
                            "Calcular Notas",
                            size="4",
                            weight="bold",
                            text_align="center",
                            # color=...,
                        ),
                        height="100%",
                    ),
                    min_height="120px",
                    padding="14px",
                    border_radius="18px",
                    border="1px solid",
                    cursor="pointer",
                    on_click=InicioState.ir_a_calcular_notas,
                    # border_color=...,
                    # background=...,
                ),
                # 2. Asistencia (vista futura en InicioState)
                rx.box(
                    rx.center(
                        rx.text(
                            "Asistencia",
                            size="4",
                            weight="bold",
                            text_align="center",
                            # color=...,
                        ),
                        height="100%",
                    ),
                    min_height="120px",
                    padding="14px",
                    border_radius="18px",
                    border="1px solid",
                    cursor="pointer",
                    # on_click=InicioState.ir_a_asistencia,
                    # border_color=...,
                    # background=...,
                ),
                # 3. Humor (vista futura en InicioState)
                rx.box(
                    rx.center(
                        rx.text(
                            "Humor",
                            size="4",
                            weight="bold",
                            text_align="center",
                            # color=...,
                        ),
                        height="100%",
                    ),
                    min_height="120px",
                    padding="14px",
                    border_radius="18px",
                    border="1px solid",
                    cursor="pointer",
                    # on_click=InicioState.ir_a_humor, 
                    # border_color=...,
                    # background=...,
                ),
                # 4. Nota mas alta de los ejercicios guardados (solo lectura, sin clic)
                rx.box(
                    rx.vstack(
                        rx.text(
                            "Nota mas alta de los ejercicios guardados",
                            size="3",
                            weight="bold",
                            text_align="center",
                            # color=...,
                        ),
                        rx.text(
                            EjerciciosState.nota_mas_alta,
                            size="6",
                            weight="bold",
                            text_align="center",
                            # color=...,
                        ),
                        justify="center",
                        align="center",
                        height="100%",
                        spacing="2",
                    ),
                    min_height="120px",
                    padding="14px",
                    border_radius="18px",
                    border="1px solid",
                    on_click=InicioState.ir_a_ejercicios,
                    # border_color=...,
                    # background=...,
                ),
                columns="2",
                spacing="4",
                width="100%",
            ),
            flex="1",
            width="100%",
            padding="16px",
            border_radius="20px",
            border="1px solid",
            # border_color=...,
            # background=...,
        ),
        flex="1",
        width="100%",
        padding="16px",
        spacing="4",
        on_mount=[
            InicioState.cargar_inicio,
            EjerciciosState.cargar_ejercicios,
        ],
        # background=...,
    )