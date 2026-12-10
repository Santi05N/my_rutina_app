import reflex as rx
from ..states.rutina_state import RutinaState
from ..states.lista_rutinas_state import ListaRutinasState
from ..components.editor_nombre_rutina import name_editor_component, Edit
from ..components.elemento_basico import elemento_box



def vista_rutina() -> rx.Component:
    return rx.cond(
        RutinaState.rutina,
        rx.vstack(
            # Parte de arriba: nombre de la rutina, botón para editar nombre y selector de sexo
            rx.hstack(
                rx.button(
                    rx.icon("reply", size=24),
                    rx.text("Atras"),
                    on_click=RutinaState.volver_a_lista
                ),
                rx.text(RutinaState.rutina.nombre, weight="bold", size="5"),
                rx.button(
                    rx.icon("pencil"),
                    variant="soft",
                    on_click=Edit.start_editing # Funcion que cambie el nombre de la rutina, 
                                # y un componente que aparezca en medio de la pantalla para cambiar el nombre
                ),
                rx.spacer(),
                rx.select(
                    ["M", "F"],
                    value=RutinaState.rutina.sexo,
                    on_change=RutinaState.cambiar_sexo,
                ),
                align="center",
                width="100%",
                padding="8px 4px",
            ),

            rx.divider(),

            # Parte de en medio: lista de elementos agregados y botón para agregar elementos
            rx.vstack(
                rx.foreach(
                    RutinaState.rutina.elementos,
                    lambda item, idx: rx.hstack(
                        rx.vstack(
                            rx.icon_button(
                                rx.icon("chevron-up", size=16),
                                size="3",
                                variant="soft",
                                disabled=idx == 0,
                                on_click=RutinaState.mover_elemento(idx, -1),
                                cursor="pointer",
                            ),
                            rx.icon_button(
                                rx.icon("chevron-down", size=16),
                                size="3",
                                variant="soft",
                                disabled=idx == RutinaState.rutina.elementos.length() - 1,
                                on_click=RutinaState.mover_elemento(idx, 1),
                                cursor="pointer",
                            ),
                            spacing="1",
                        ),
                        elemento_box(item, "borrar", indice=idx, repetido=RutinaState.indices_repetidos[idx]),
                        border=rx.cond(
                            RutinaState.indices_repetidos[idx],
                            "2px solid #dc2626",
                            "2px solid transparent",
                        ),
                        border_radius="10px",
                        padding="4px",
                        align="center",
                        spacing="2",
                        width="100%",
                    ),
                ),
                rx.button(
                    "Agregar elementos",
                    on_click=ListaRutinasState.abrir_elementos,
                    disabled=RutinaState.rutina.elementos.length() >= 10,
                ),
                spacing="3",
                width="100%",
            ),
            # Separador para que la nota de dificultad este siempre al final
            # rx.spacer(),

            rx.divider(),

            # Parte de abajo: dificultad total en color negro y tamaño grande
            
            rx.hstack(
                rx.alert_dialog.root(
                    rx.alert_dialog.trigger(
                        rx.button(
                            rx.icon("trash-2", size=18),
                            rx.text("Eliminar rutina"),
                            color_scheme="red",
                            variant="soft",
                            cursor="pointer",
                        ),
                    ),
                    rx.alert_dialog.content(
                        rx.alert_dialog.title("Eliminar rutina"),
                        rx.alert_dialog.description(
                            "¿Seguro que deseas eliminar esta rutina? Esta acción se guardará en la base de datos y no se puede deshacer."
                        ),
                        rx.flex(
                            rx.alert_dialog.cancel(
                                rx.button(
                                    "Cancelar",
                                    variant="soft",
                                    color_scheme="gray",
                                    cursor="pointer",
                                ),
                            ),
                            rx.alert_dialog.action(
                                rx.button(
                                    "Sí, eliminar",
                                    color_scheme="red",
                                    on_click=RutinaState.eliminar_rutina_actual,
                                    cursor="pointer",
                                ),
                            ),
                            spacing="3",
                            justify="end",
                            margin_top="16px",
                        ),
                        max_width="420px",
                    ),
                ),
                rx.text(
                    f"Diff: {RutinaState.rutina.dificultad}",
                    size="8",
                    weight="bold",
                    padding="0 4px",
                ),
                align="center",
                spacing="3",
            ),

            rx.cond(
                RutinaState.hay_elementos_repetidos,
                rx.hstack(
                    rx.icon("triangle-alert", size=18, color="#dc2626"),
                    rx.text(
                        "Hay elementos repetidos (no se suman en la dificultad).",
                        color="#dc2626",
                        weight="medium",
                        size="3",
                    ),
                    align="center",
                    spacing="2",
                    padding="8px 12px",
                    border_radius="8px",
                    border="1px solid rgba(220, 38, 38, 0.35)",
                    background_color="rgba(220, 38, 38, 0.08)",
                ),
            ),

            # Componente para editar nombre
            rx.cond(
                Edit.is_editing,
                name_editor_component(),
            ),
            spacing="4",
            width="100%",        
        ),
        rx.vstack(
            rx.text("No hay ninguna rutina seleccionada."),
            rx.button(
                "Volver a la lista",
                on_click=RutinaState.volver_a_lista,
            ),
            spacing="3",
            width="100%",
        ),
    )