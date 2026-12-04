import reflex as rx
from ..states.auth_state import AuthState

def vista_registro() -> rx.Component:
    return rx.center(
        rx.card(
            rx.vstack(
                rx.heading("Crear cuenta", size="6", align="center"),
                rx.vstack(
                    rx.text("Usuario", size="2", weight="medium"),
                    rx.input(
                        value=AuthState.usuario,
                        on_change=AuthState.set_usuario,
                        placeholder="Elige un nombre de usuario",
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
                        placeholder="Escribe una contraseña",
                        width="100%",
                        size="3",
                    ),
                    spacing="1",
                    width="100%",
                ),
                rx.vstack(
                    rx.text("Confirmar contraseña", size="2", weight="medium"),
                    rx.input(
                        type="password",
                        value=AuthState.confirm_password,
                        on_change=AuthState.set_confirm_password,
                        placeholder="Repite la contraseña",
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
                rx.button(
                    "Registrarme",
                    on_click=AuthState.registrar,
                    loading=AuthState.cargando,
                    width="100%",
                    size="3",
                    cursor="pointer",
                ),
                rx.button(
                    "Volver a iniciar sesión",
                    on_click=AuthState.ir_a_login,
                    variant="ghost",
                    width="100%",
                    size="2",
                    cursor="pointer",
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