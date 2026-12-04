import reflex as rx
from ..states.calculadora_notas_state import CalculadoraNotasState, OpcionDesglose
from ..states.inicio_state import InicioState


def _tarjeta_opcion(opcion: OpcionDesglose) -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.text(
                f"Ejecucion: {opcion.ejecucion}",
                size="3",
                weight="bold",
                # color=...,
            ),
            rx.text(
                f"ToF: {opcion.tof}  |  Horizontal: {opcion.horizontal}",
                size="2",
                # color=...,
            ),
            spacing="1",
            align="start",
        ),
        rx.text(
            f"= {opcion.total}",
            size="4",
            weight="bold",
            # color=...,
        ),
        justify="between",
        align="center",
        width="100%",
        padding="12px 14px",
        border_radius="12px",
        border="1px solid",
        # border_color=...,
        # background=...,
    )


def vista_calcular_notas() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.button(
                rx.icon("arrow-left", size=16),
                rx.text("Atras"),
                on_click=InicioState.ir_a_panel,
                cursor="pointer",
                # color_scheme=...,
                # variant=...,
            ),
            rx.spacer(),
            rx.heading(
                "Calcular Notas",
                size="5",
                # color=...,
            ),
            width="100%",
            align="center",
        ),
        # Origen de la dificultad: rutina guardada o manual
        rx.vstack(
            rx.text(
                "Dificultad de referencia",
                size="3",
                weight="bold",
                # color=...,
            ),
            rx.hstack(
                rx.button(
                    "Rutina guardada",
                    on_click=lambda: CalculadoraNotasState.set_modo_dificultad("rutina"),
                    cursor="pointer",
                    # color_scheme=...,
                    # variant=...,
                ),
                rx.button(
                    "Otra dificultad",
                    on_click=lambda: CalculadoraNotasState.set_modo_dificultad("manual"),
                    cursor="pointer",
                    # color_scheme=...,
                    # variant=...,
                ),
                spacing="2",
                width="100%",
            ),
            rx.cond(
                CalculadoraNotasState.modo_dificultad == "rutina",
                rx.select(
                    CalculadoraNotasState.opciones_rutinas,
                    on_change=CalculadoraNotasState.seleccionar_rutina_por_etiqueta,
                    placeholder="Selecciona una rutina...",
                    width="100%",
                    # color_scheme=...,
                ),
                rx.input(
                    value=CalculadoraNotasState.dificultad_manual,
                    on_change=CalculadoraNotasState.set_dificultad_manual,
                    type="number",
                    step="any",
                    placeholder="Ingresa dificultad...",
                    width="100%",
                    # color_scheme=...,
                ),
            ),
            rx.text(
                f"Dificultad aplicada: {CalculadoraNotasState.dificultad_activa}",
                size="2",
                weight="medium",
                # color=...,
            ),
            width="100%",
            padding="12px",
            border_radius="14px",
            border="1px solid",
            spacing="2",
            # border_color=...,
            # background=...,
        ),
        # Nota final deseada
        rx.vstack(
            rx.text(
                "Nota final que deseas obtener",
                size="3",
                weight="bold",
                # color=...,
            ),
            rx.input(
                value=CalculadoraNotasState.nota_deseada,
                on_change=CalculadoraNotasState.set_nota_deseada,
                type="number",
                step="any",
                placeholder="Ej. 52.50",
                width="100%",
                # color_scheme=...,
            ),
            width="100%",
            padding="12px",
            border_radius="14px",
            border="1px solid",
            spacing="2",
            # border_color=...,
            # background=...,
        ),
        # Ordenar por mayor ejecución o mayor ToF
        rx.hstack(
            rx.text(
                "Ordenar por:",
                size="2",
                weight="bold",
                # color=...,
            ),
            rx.button(
                "Mayor Ejecucion",
                on_click=lambda: CalculadoraNotasState.set_criterio_orden("E"),
                cursor="pointer",
                size="2",
                # color_scheme=...,
                # variant=...,
            ),
            rx.button(
                "Mayor ToF",
                on_click=lambda: CalculadoraNotasState.set_criterio_orden("ToF"),
                cursor="pointer",
                size="2",
                # color_scheme=...,
                # variant=...,
            ),
            align="center",
            spacing="2",
            width="100%",
        ),
        # Aviso o lista de opciones
        rx.cond(
            CalculadoraNotasState.mensaje_aviso != "",
            rx.text(
                CalculadoraNotasState.mensaje_aviso,
                size="2",
                # color=...,
            ),
            rx.box(
                rx.vstack(
                    rx.foreach(
                        CalculadoraNotasState.opciones_desglose,
                        _tarjeta_opcion,
                    ),
                    spacing="2",
                    width="100%",
                ),
                flex="1",
                width="100%",
                overflow_y="auto",
                padding="10px",
                border_radius="14px",
                border="1px solid",
                # border_color=...,
                # background=...,
            ),
        ),
        flex="1",
        width="100%",
        padding="16px",
        spacing="3",
        on_mount=CalculadoraNotasState.sincronizar_rutinas,
        # background=...,
    )