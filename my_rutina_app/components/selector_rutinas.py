import reflex as rx
from ..states.lista_rutinas_state import ListaRutinasState
from ..states.rutina_state import RutinaState


def selector_rutinas() -> rx.Component:
    return rx.hstack(
            rx.foreach(
                ListaRutinasState.rutinas,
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
                    on_click=RutinaState.abrir_rutina(rutina.id),
                    variant=rx.cond(
                        ListaRutinasState.rutina_activa_id == rutina.id,
                        "solid",
                        "soft",
                    ),
                    color_scheme=rx.cond(
                        ListaRutinasState.rutina_activa_id == rutina.id,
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
                on_click=lambda: ListaRutinasState.crear_rutina(),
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