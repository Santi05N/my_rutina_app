import reflex as rx
from ..states.auth_state import AuthState
from .vista_login import vista_login
from .vista_registro import vista_registro

def auth_gate(contenido_principal: rx.Component) -> rx.Component:
    """Muestra login o registro si no ha iniciado sesión; si sí, muestra la app."""
    return rx.cond(
        AuthState.autenticado,
        contenido_principal,
        rx.cond(
            AuthState.vista_auth == "registro",
            vista_registro(),
            vista_login(),
        ),
    )