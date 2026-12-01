import reflex as rx
from ..states.rutina_state import RutinaState

class Edit(rx.State):
    
    name: str = RutinaState.rutina_activa.nombre
    draft_name: str = ""
    is_editing: bool = False

    def start_editing(self):
        """Activa el modo edición cargando el nombre actual."""
        self.draft_name = self.name
        self.is_editing = True

    def set_draft_name(self, value: str):
        """Actualiza el texto temporal mientras se escribe."""
        self.draft_name = value

    def confirm_name(self):
        """Guarda el nombre si no está vacío y cierra el modo edición."""
        cleaned = self.draft_name.strip()
        if cleaned:
            self.name = cleaned
        self.is_editing = False
        RutinaState.rutina_activa.nombre = self.name

    def cancel_editing(self):
        """Cancela la edición sin guardar cambios."""
        self.is_editing = False

    def handle_key_down(self, key: str):
        """Permite confirmar con Enter o cancelar con Escape."""
        if key == "Enter":
            self.confirm_name()
        elif key == "Escape":
            self.cancel_editing()

def name_editor_component() -> rx.Component:
    """Componente de edición centrado: 80vw de ancho por 25vh de alto."""
    return rx.box(
        rx.hstack(
            rx.input(
                value=Edit.name,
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