import reflex as rx
from ..states.lista_rutinas_state import ListaRutinasState
from ..states.rutina_state import RutinaState


def selector_rutinas() -> rx.Component:
    return rx.hstack(
            rx.foreach(
                ListaRutinasState.rutinas,
                lambda rutina: rx.button(
                    rx.hstack(
                        rx.text(rutina.nombre, weight="bold", color="#000", size="4"),
                        rx.badge(
                            f"Diff: {rutina.dificultad}",
                            variant="surface",
                            background="orange",
                            color="#000",
                        ),
                        rx.badge(
                            f"{rutina.elementos.length()}/10",
                            variant="surface",
                            background="gray",
                            color="#000",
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
                    background=rx.cond(
                        ListaRutinasState.rutina_activa_id == rutina.id,
                        "#007dfa",
                        "#838f9a",
                    ),
                    cursor="pointer",
                    width="100%",
                    #height="20vp",
                    padding="14px 16px",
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