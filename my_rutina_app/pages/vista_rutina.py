import reflex as rx
from ..states.rutina_state import RutinaState
from ..components.editor_nombre_rutina import name_editor_component, Edit
from ..components.elemento_basico import elemento_box



def vista_rutina() -> rx.Component:
    return rx.vstack(
        # Parte de arriba: nombre de la rutina, botón para editar nombre y selector de sexo
        rx.hstack(
            rx.button(
                rx.icon("reply", size=24),
                rx.text("Atras"),
                on_click=RutinaState.ir_a_lista
            ),
            rx.text(RutinaState.rutina_activa.nombre, weight="bold", size="5"),
            rx.button(
                rx.icon("pencil"),
                variant="soft",
                on_click=Edit.start_editing # Funcion que cambie el nombre de la rutina, 
                             # y un componente que aparezca en medio de la pantalla para cambiar el nombre
            ),
            rx.spacer(),
            rx.select(
                ["M", "F"],
                value=RutinaState.rutina_activa.sexo,
                on_change=lambda _: RutinaState.cambiar_sexo(),
            ),
            align="center",
            width="100%",
            padding="8px 4px",
        ),

        rx.divider(),

        # Parte de en medio: lista de elementos agregados y botón para agregar elementos
        rx.vstack(
            rx.foreach(
                RutinaState.rutina_activa.elementos,
                lambda item: elemento_box(item, "borrar"),
            ),
            rx.button(
                "Agregar elementos",
                on_click=RutinaState.abrir_elementos
            ),
            spacing="3",
            width="100%",
        ),
        # Separador para que la nota de dificultad este siempre al final
        # rx.spacer(),

        rx.divider(),

        # Parte de abajo: dificultad total en color negro y tamaño grande
        rx.text(
            f"Diff: {RutinaState.rutina_activa.dificultad_total}",
            size="8",
            weight="bold",
            padding="0 4px",
        ),

        # Componente para editar nombre
        rx.cond(
            Edit.is_editing,
            name_editor_component(),
        ),
        spacing="4",
        width="100%",        
    )