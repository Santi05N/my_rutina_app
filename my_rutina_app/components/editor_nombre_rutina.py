import reflex as rx
from ..states.rutina_state import RutinaState

class Edit(rx.State):
    draft_name: str = ""
    is_editing: bool = False

    @rx.event
    async def start_editing(self):
        """Activa el modo edición cargando el nombre actual de la rutina."""
        rutina_estado = await self.get_state(RutinaState)
        if rutina_estado.rutina is not None:
            self.draft_name = rutina_estado.rutina.nombre
        else:
            self.draft_name = ""
        self.is_editing = True

    @rx.event
    def set_draft_name(self, value: str):
        """Actualiza el texto temporal mientras se escribe."""
        self.draft_name = value

    @rx.event
    async def confirm_name(self):
        """Guarda el nombre si no está vacío y cierra el modo edición."""
        cleaned = self.draft_name.strip()
        if cleaned:
            rutina_estado = await self.get_state(RutinaState)
            await rutina_estado.set_nombre_rutina(cleaned)
        self.is_editing = False

    @rx.event
    def cancel_editing(self):
        """Cancela la edición sin guardar cambios."""
        self.is_editing = False

def name_editor_component() -> rx.Component:
    """Componente de edición centrado: 80vw de ancho por 25vh de alto."""
    return rx.box(
        rx.hstack(
            rx.input(
                value=Edit.draft_name,
                placeholder="Escribe el nuevo nombre...",
                on_change=Edit.set_draft_name,
                autofocus=True,
                width="100%",
                size="3",
            ),
            rx.button(
                "Confirmar",
                on_click=Edit.confirm_name,
                size="3",
                cursor="pointer",
            ),
            spacing="3",
            align="center",
            justify="center",
            width="100%",
            height="100%",
            padding="20px",
        ),
        # Centrado exacto en medio de la pantalla
        position="fixed",
        top="50%",
        left="50%",
        transform="translate(-50%, -50%)",
        width="80vw",
        height="25vh",
        z_index="1000",
        # Estilo visual del contenedor
        background=rx.color_mode_cond(
            light="#ffffff",
            dark="#18181b",
        ),
        border=rx.color_mode_cond(
            light="1px solid rgba(0, 0, 0, 0.12)",
            dark="1px solid rgba(255, 255, 255, 0.16)",
        ),
        border_radius="16px",
        box_shadow="0 16px 40px rgba(0, 0, 0, 0.35)",
    )