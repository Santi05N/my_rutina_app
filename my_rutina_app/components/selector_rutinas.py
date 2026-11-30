import reflex as rx
from ..states.rutina_state import RutinaState
from ..states.nav_state import NavState


def selector_rutinas() -> rx.Component:
    return rx.hstack(
            rx.foreach(
                RutinaState.rutinas,
                lambda rutina: rx.button(
                    rx.hstack(
                        rx.text(rutina.nombre, weight="bold"),
                        rx.badge(
                            f"Diff: {rutina.dificultad_total}",
                            variant="surface",
                            color_scheme="blue",
                        ),
                        rx.badge(
                            f"{rutina.elementos.length()}/10",
                            variant="surface",
                            color_scheme="gray",
                        ),
                        spacing="2",
                        align="center",
                    ),
                    on_click=lambda: RutinaState.abrir_rutina_en_vista(rutina.id),
                    variant=rx.cond(
                        RutinaState.rutina_activa_id == rutina.id,
                        "solid",
                        "soft",
                    ),
                    color_scheme=rx.cond(
                        RutinaState.rutina_activa_id == rutina.id,
                        "blue",
                        "gray",
                    ),
                    cursor="pointer",
                    width="100%",
                    height="20vp",
                ),
            ),
            rx.button(
                "+ Nueva rutina",
                on_click=lambda: RutinaState.crear_rutina(),
                variant="outline",
                color_scheme="green",
                cursor="pointer",
                width="100%"
            ),
            spacing="3",
            wrap="wrap",
            align="center",
            width="100%",
        )