import reflex as rx
from ..states.auth_state import AuthState

def _placeholder_imagen_login() -> rx.Component:
    """Espacio reservado en el centro del login para agregar la imagen después."""
    # return rx.center(
    #     rx.vstack(
    #         rx.icon("image", size=36),
    #         rx.text("Espacio para imagen", size="2", color="gray"),
    #         spacing="1",
    #         align="center",
    #     ),
    #     width="180px",
    #     height="180px",
    #     border="2px dashed var(--gray-a6)",
    #     border_radius="16px",
    #     background="var(--gray-a2)",
    # )
    return rx.image(
            src="/IMG-20261115-WA0017.jpg",
            border="4px solid #555",
            border_radius="16px",
        ),

def vista_login() -> rx.Component:
    return rx.center(
        rx.card(
            rx.vstack(
                rx.heading("Iniciar sesión", size="6", align="center"),
                _placeholder_imagen_login(),
                rx.vstack(
                    rx.text("Usuario", size="2", weight="medium"),
                    rx.input(
                        value=AuthState.usuario,
                        on_change=AuthState.set_usuario,
                        placeholder="Tu usuario",
                        width="100%",
                        size="3",
                    ),
                    spacing="1",
                    width="100%",
                ),
                rx.vstack(
                    rx.text("Contraseña", size="2", weight="medium"),
                    rx.input(
                        type="password",
                        value=AuthState.password,
                        on_change=AuthState.set_password,
                        placeholder="Tu contraseña",
                        width="100%",
                        size="3",
                    ),
                    spacing="1",
                    width="100%",
                ),
                rx.cond(
                    AuthState.mensaje_error != "",
                    rx.callout(
                        AuthState.mensaje_error,
                        icon="triangle_alert",
                        color_scheme="red",
                        width="100%",
                    ),
                ),
                rx.cond(
                    AuthState.mensaje_exito != "",
                    rx.callout(
                        AuthState.mensaje_exito,
                        icon="check",
                        color_scheme="green",
                        width="100%",
                    ),
                ),
                rx.button(
                    "Entrar",
                    on_click=AuthState.login,
                    loading=AuthState.cargando,
                    width="100%",
                    size="3",
                    cursor="pointer",
                ),
                rx.divider(),
                rx.hstack(
                    rx.text("¿No tienes cuenta?", size="2", color="gray"),
                    rx.button(
                        "Registrarse",
                        on_click=AuthState.ir_a_registro,
                        variant="ghost",
                        size="2",
                        cursor="pointer",
                    ),
                    align="center",
                    justify="center",
                    spacing="1",
                ),
                spacing="4",
                align="center",
                width="100%",
            ),
            width="100%",
            max_width="420px",
            padding="24px",
        ),
        min_height="100vh",
        padding="16px",
    )