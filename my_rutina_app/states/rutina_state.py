import uuid
import reflex as rx
from my_rutina_app.models import Elemento, Rutina
from ..states.lista_rutinas_state import ListaRutinasState
from decimal import Decimal, ROUND_HALF_UP


class RutinaState(rx.State):

    rutina: Rutina | None = None

    def _recalcular_dificultad(self):
        if self.rutina is None:
            return     
           
        dificultad_total = Decimal("0")
        trif_o_quad = 0
        for elem in self.rutina.elementos:
            dificultad_total += Decimal(str(elem.dificultad))
            if "triffis" in elem.nombre.lower() or "quadriffis" in elem.nombre.lower():
                trif_o_quad += 1

        if self.rutina.sexo == "M":
            if trif_o_quad > 5:
                dificultad_total += Decimal((trif_o_quad - 5) * 3)
        else:
            if trif_o_quad > 2:
                dificultad_total += Decimal((trif_o_quad - 2) * 3)

        dificultad_limpia = dificultad_total.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        self.rutina.dificultad = float(dificultad_limpia)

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

    @rx.event
    async def mover_elemento(self, indice: int, direccion: int):
        if self.rutina is None:
            return

        nuevo_indice = indice + direccion
        elementos = self.rutina.elementos

        if not (0 <= indice < len(elementos)) or not (0 <= nuevo_indice < len(elementos)):
            return

        elementos[indice], elementos[nuevo_indice] = elementos[nuevo_indice], elementos[indice]
        self.rutina.elementos = elementos
        self._recalcular_dificultad()
        await self._sincronizar_con_lista()

    @rx.event   
    async def volver_a_lista(self):
        await self._sincronizar_con_lista()
        lista_state = await self.get_state(ListaRutinasState)
        await lista_state.guardar_en_bd()
        lista_state.ir_a_lista()

    @rx.event
    async def eliminar_rutina_actual(self):
        if self.rutina is None:
            return

        rutina_id = str(self.rutina.id)
        lista_state = await self.get_state(ListaRutinasState)
        await lista_state.eliminar_rutina(rutina_id)
        self.rutina = None