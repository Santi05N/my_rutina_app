import uuid
import reflex as rx
from my_rutina_app.models import Elemento, Rutina


class RutinaState(rx.State):
    rutinas: list[Rutina] = []
    rutina_activa_id: str = ""
    mostrar_elementos: bool = False
    vista_actual: str = "lista"  # "lista" o "rutina"
    
    def ir_a_lista(self):
        self.vista_actual = "lista"

    def ir_a_rutina(self):
        self.vista_actual = "rutina"


    def abrir_rutina_en_vista(self, rutina_id: str):
        self.vista_actual = "rutina"
        return self.seleccionar_rutina(rutina_id)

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

    def _recalcular_dificultad(self, rutina: Rutina):
        dificultad_total = 0
        trif_o_quad = 0
        for elem in rutina.elementos:
            dificultad_total += elem.dificultad
            if "triffis" in elem.nombre.lower() or "quadriffis" in elem.nombre.lower():
                trif_o_quad += 1

        if rutina.sexo == "M":
            if trif_o_quad > 5:
                dificultad_total += (trif_o_quad - 5) * 3
        else:
            if trif_o_quad > 2:
                dificultad_total += (trif_o_quad - 2) * 3

        rutina.dificultad_total = dificultad_total

    def cambiar_sexo(self):
        for i, r in enumerate(self.rutinas):
            if str(r.id) == self.rutina_activa_id:
                r.sexo = "F" if r.sexo == "M" else "M"
                self._recalcular_dificultad(r)
                self.rutinas[i] = r
                break

    def agregar_elemento(self, item: Elemento):
        for i, r in enumerate(self.rutinas):
            if str(r.id) == self.rutina_activa_id:
                if len(r.elementos) >= 10:
                    return
                r.elementos.append(item)
                self._recalcular_dificultad(r)
                self.rutinas[i] = r
                break

    def set_nombre_rutina(self, nombre: str):
        self.rutina_activa.nombre = nombre

    def abrir_elementos(self):
        self.mostrar_elementos = True

    def cerrar_elementos(self):
        self.mostrar_elementos = False