import reflex as rx
from .auth_state import AuthState
from .nav_state import NavState

class InicioState(rx.State):
    # "panel" | "calcular_notas" | "asistencia" | "humor"
    subvista_inicio: str = "panel"
    nombre_usuario_saludo: str = "Usuario"

    @rx.event
    async def cargar_inicio(self):
        auth = await self.get_state(AuthState)
        if auth.autenticado and auth.usuario_actual:
            self.nombre_usuario_saludo = auth.usuario_actual
        else:
            self.nombre_usuario_saludo = "Usuario"

    @rx.event
    def ir_a_panel(self):
        self.subvista_inicio = "panel"

    @rx.event
    def ir_a_calcular_notas(self):
        self.subvista_inicio = "calcular_notas"

    @rx.event
    def ir_a_asistencia(self):
        self.subvista_inicio = "asistencia"

    @rx.event
    def ir_a_humor(self):
        self.subvista_inicio = "humor"

    @rx.event
    async def ir_a_ejercicios(self):
        navbar = await self.get_state(NavState)
        navbar.ir_a("Ejercicios")