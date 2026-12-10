import reflex as rx
from ..states.asistencia_state import AsistenciaState
from ..states.inicio_state import InicioState


def _celda_dia(celda: dict[str, str | bool]) -> rx.Component:
    return rx.cond(
        celda["dia"] == "",
        rx.box(height="42px"),
        rx.center(
            rx.text(
                celda["dia"],
                size="3",
                weight=rx.cond(celda["asistio"] | celda["es_hoy"], "bold", "regular"),
                color=rx.cond(
                    celda["asistio"],
                    "#15803d",
                    rx.cond(celda["es_hoy"], "#2563eb", "inherit"),
                ),
            ),
            height="42px",
            border_radius="10px",
            border=rx.cond(
                celda["es_hoy"],
                "2px solid #2563eb",
                rx.cond(
                    celda["asistio"],
                    "1px solid #16a34a",
                    "1px solid var(--gray-4)",
                ),
            ),
            background_color=rx.cond(
                celda["asistio"],
                "rgba(22, 163, 74, 0.18)",
                "var(--gray-2)",
            ),
            user_select="none",
        ),
    )


def vista_asistencia() -> rx.Component:
    dias_semana = ["L", "M", "X", "J", "V", "S", "D"]

    return rx.vstack(
        # Cabecera con botón Atrás
        rx.hstack(
            rx.button(
                rx.icon("arrow-left", size=16),
                rx.text("Atras"),
                variant="soft",
                on_click=InicioState.ir_a_panel,
                cursor="pointer",
            ),
            rx.heading("Asistencia", size="6"),
            rx.spacer(),
            rx.badge(
                f"Total: {AsistenciaState.total_asistencias}",
                color_scheme="green",
                variant="soft",
                size="2",
            ),
            align="center",
            width="100%",
        ),
        # Tarjeta para marcar asistencia del día actual
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.vstack(
                        rx.text("Asistencia de hoy", size="4", weight="bold"),
                        rx.text(
                            AsistenciaState.fecha_hoy,
                            size="2",
                            color="var(--gray-10)",
                        ),
                        spacing="1",
                        align="start",
                    ),
                    rx.spacer(),
                    rx.checkbox(
                        "Asistí hoy",
                        checked=AsistenciaState.asistio_hoy,
                        on_change=AsistenciaState.toggle_asistencia_hoy,
                        size="3",
                        cursor="pointer",
                    ),
                    align="center",
                    width="100%",
                ),
                rx.cond(
                    AsistenciaState.asistio_hoy,
                    rx.hstack(
                        rx.icon("circle-check", size=16, color="#16a34a"),
                        rx.text(
                            "Asistencia guardada para hoy.",
                            size="2",
                            color="#16a34a",
                            weight="medium",
                        ),
                        spacing="2",
                        align="center",
                    ),
                    rx.text(
                        "Marca la casilla para registrar tu asistencia de hoy.",
                        size="2",
                        color="var(--gray-10)",
                    ),
                ),
                spacing="3",
                width="100%",
            ),
            width="100%",
            padding="16px",
            border_radius="16px",
            border="1px solid var(--gray-5)",
            background_color="var(--gray-1)",
        ),
        # Calendario de asistencias (solo lectura para días anteriores)
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.icon_button(
                        rx.icon("chevron-left", size=18),
                        variant="soft",
                        on_click=AsistenciaState.mes_anterior,
                        cursor="pointer",
                    ),
                    rx.spacer(),
                    rx.text(AsistenciaState.titulo_mes, size="4", weight="bold"),
                    rx.spacer(),
                    rx.icon_button(
                        rx.icon("chevron-right", size=18),
                        variant="soft",
                        on_click=AsistenciaState.mes_siguiente,
                        cursor="pointer",
                    ),
                    align="center",
                    width="100%",
                ),
                rx.grid(
                    *[
                        rx.center(
                            rx.text(d, size="2", weight="bold", color="var(--gray-10)")
                        )
                        for d in dias_semana
                    ],
                    columns="7",
                    spacing="2",
                    width="100%",
                ),
                rx.grid(
                    rx.foreach(
                        AsistenciaState.dias_calendario,
                        _celda_dia,
                    ),
                    columns="7",
                    spacing="2",
                    width="100%",
                ),
                rx.hstack(
                    rx.hstack(
                        rx.box(
                            width="12px",
                            height="12px",
                            border_radius="3px",
                            background_color="rgba(22, 163, 74, 0.25)",
                            border="1px solid #16a34a",
                        ),
                        rx.text("Asistió", size="1", color="var(--gray-10)"),
                        spacing="1",
                        align="center",
                    ),
                    rx.hstack(
                        rx.box(
                            width="12px",
                            height="12px",
                            border_radius="3px",
                            border="2px solid #2563eb",
                        ),
                        rx.text("Hoy", size="1", color="var(--gray-10)"),
                        spacing="1",
                        align="center",
                    ),
                    rx.spacer(),
                    rx.text(
                        "Días anteriores: solo lectura",
                        size="1",
                        color="var(--gray-9)",
                    ),
                    width="100%",
                    align="center",
                    spacing="3",
                    padding_top="4px",
                ),
                spacing="3",
                width="100%",
            ),
            width="100%",
            padding="16px",
            border_radius="16px",
            border="1px solid var(--gray-5)",
            background_color="var(--gray-1)",
        ),
        spacing="4",
        width="100%",
        max_width="520px",
        margin_x="auto",
        padding="16px",
        on_mount=AsistenciaState.cargar_asistencias,
    )
