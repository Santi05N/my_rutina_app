import uuid
import reflex as rx
from my_rutina_app.models import Elemento, Rutina
from ..states.lista_rutinas_state import ListaRutinasState


class RutinaState(rx.State):

    rutina: Rutina | None = None

    def _recalcular_dificultad(self):
        if self.rutina is None:
            return     
           
        dificultad_total = 0
        trif_o_quad = 0
        for elem in self.rutina.elementos:
            dificultad_total += elem.dificultad
            if "triffis" in elem.nombre.lower() or "quadriffis" in elem.nombre.lower():
                trif_o_quad += 1

        if self.rutina.sexo == "M":
            if trif_o_quad > 5:
                dificultad_total += (trif_o_quad - 5) * 3
        else:
            if trif_o_quad > 2:
                dificultad_total += (trif_o_quad - 2) * 3

        self.rutina.dificultad_total = dificultad_total

    async def _sincronizar_con_lista(self):
        if self.rutina is None:
            return
        lista_state = await self.get_state(ListaRutinasState)
        for i, r in enumerate(lista_state.rutinas):
            if str(r.id) == str(self.rutina.id):
                lista_state.rutinas[i] = self.rutina
                break

    @rx.event
    async def abrir_rutina(self, rutina_id: str):
        lista_state = await self.get_state(ListaRutinasState)
        lista_state.abrir_rutina_en_vista(rutina_id)

        for r in lista_state.rutinas:
            if str(r.id) == str(rutina_id):
                self.rutina = r
                break

    @rx.event
    async def cambiar_sexo(self):
        if self.rutina is None:
            return
        self.rutina.sexo = "F" if self.rutina.sexo == "M" else "M"
        self._recalcular_dificultad()
        await self._sincronizar_con_lista()

    @rx.event
    async def set_nombre_rutina(self, nombre: str):
        if self.rutina is None:
            return
        self.rutina.nombre = nombre
        await self._sincronizar_con_lista()

    @rx.event
    async def agregar_elemento(self, item: Elemento):
        if self.rutina is None or len(self.rutina.elementos) >= 10:
            return
        self.rutina.elementos.append(item)
        self._recalcular_dificultad()
        await self._sincronizar_con_lista()

    @rx.event
    async def quitar_elemento(self, indice: int):
        if self.rutina is None or not (0 <= indice < len(self.rutina.elementos)):
            return
        self.rutina.elementos.pop(indice)
        self._recalcular_dificultad()
        await self._sincronizar_con_lista()
