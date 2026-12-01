import reflex as rx
import uuid
from my_rutina_app.models import Elemento, Rutina

class ListaRutinasState(rx.State):
    rutinas: list[Rutina] = []
    mostrar_elementos: bool = False
    vista_actual: str = "lista"  # "lista" o "rutina"
    rutina_activa_id: str = ""
        
    def ir_a_lista(self):
        self.vista_actual = "lista"

    def ir_a_rutina(self):
        self.vista_actual = "rutina"

    # Crear funcion para leer la base de datos y cargar rutinas
    def get_rutinas(self):
        ...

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