import reflex as rx
import uuid
from my_rutina_app.models import Elemento, Rutina
from ..db.mongo import cargar_rutinas_db, guardar_rutinas_db
from .auth_state import AuthState


def _serializar_rutina(rutina: Rutina) -> dict:
    if hasattr(rutina, "model_dump"):
        return rutina.model_dump()
    return rutina.dict()

class ListaRutinasState(rx.State):
    rutinas: list[Rutina] = []
    mostrar_elementos: bool = False
    vista_actual: str = "lista"  # "lista" o "rutina"
    rutina_activa_id: str = ""

    @rx.event
    def ir_a_rutina(self):
        self.vista_actual = "rutina"

    # Crear funcion para leer la base de datos y cargar rutinas
    @rx.event
    async def get_rutinas(self):
        auth = await self.get_state(AuthState)
        if not auth.autenticado or not auth.usuario_actual:
            self.rutinas = []
            return

        datos = cargar_rutinas_db(auth.usuario_actual)
        rutinas_cargadas: list[Rutina] = []
        for item in datos:
            if isinstance(item, dict):
                rutinas_cargadas.append(Rutina(**item))

        self.rutinas = rutinas_cargadas
        if self.rutinas and not self.rutina_activa_id:
            self.rutina_activa_id = str(self.rutinas[0].id)

    async def guardar_en_bd(self):
        auth = await self.get_state(AuthState)
        if not auth.autenticado or not auth.usuario_actual:
            return

        payload = [_serializar_rutina(r) for r in self.rutinas]
        guardar_rutinas_db(auth.usuario_actual, payload)


    @rx.var
    def rutina_activa(self) -> Rutina | None:
        for r in self.rutinas:
            if str(r.id) == self.rutina_activa_id:
                return r
        return self.rutinas[0] if self.rutinas else None

    def crear_rutina(self):
            nueva = Rutina(
                id=str(uuid.uuid4()),
                nombre="Nueva Rutina",
                elementos=[],
                dificultad_total=0,
                sexo="M",
            )
            self.rutinas.append(nueva)
            self.rutina_activa_id = str(nueva.id)
    
    def seleccionar_rutina(self, rutina_id: str):
        self.rutina_activa_id = str(rutina_id)

    def abrir_rutina_en_vista(self, rutina_id: str):
        self.seleccionar_rutina(rutina_id)
        self.vista_actual = "rutina"

    def abrir_elementos(self):
        self.mostrar_elementos = True

    def cerrar_elementos(self):
        self.mostrar_elementos = False