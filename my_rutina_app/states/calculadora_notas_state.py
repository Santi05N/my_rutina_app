import reflex as rx
from .lista_rutinas_state import ListaRutinasState
from pydantic import BaseModel


class OpcionDesglose(BaseModel):
    ejecucion: float = 0.0
    tof: float = 0.0
    horizontal: float = 0.0
    total: float = 0.0


class CalculadoraNotasState(rx.State):
    nota_deseada: str = ""
    modo_dificultad: str = "rutina"  # "rutina" | "manual"
    rutina_seleccionada_id: str = ""
    opciones_rutinas: list[str] = []
    dificultad_manual: str = "0.0"
    dificultad_rutina_seleccionada: float = 0.0
    criterio_orden: str = "E"  # "E" | "ToF"
    mensaje_aviso: str = ""
    opciones_desglose: list[OpcionDesglose] = []

    async def _actualizar_desde_lista_state(self):
        lista_state = await self.get_state(ListaRutinasState)
        if not lista_state.rutinas:
            await lista_state.get_rutinas()

        rutinas_actuales = list(lista_state.rutinas)
        self.opciones_rutinas = [
            f"{r.nombre} (D: {r.dificultad})" for r in rutinas_actuales
        ]

        if not rutinas_actuales:
            self.rutina_seleccionada_id = ""
            self.dificultad_rutina_seleccionada = 0.0
            return

        seleccionada = None
        if self.rutina_seleccionada_id:
            for r in rutinas_actuales:
                if str(r.id) == self.rutina_seleccionada_id:
                    seleccionada = r
                    break

        if seleccionada is None:
            seleccionada = rutinas_actuales[0]
            self.rutina_seleccionada_id = str(seleccionada.id)

        self.dificultad_rutina_seleccionada = float(seleccionada.dificultad or 0.0)

    @rx.var
    def dificultad_activa(self) -> float:
        if self.modo_dificultad == "manual":
            try:
                return round(float((self.dificultad_manual or "0").strip() or "0"), 2)
            except ValueError:
                return 0.0
        return round(float(self.dificultad_rutina_seleccionada or 0.0), 2)

    @rx.event
    async def sincronizar_rutinas(self):
        await self._actualizar_desde_lista_state()
        self._recalcular()

    @rx.event
    async def set_nota_deseada(self, val: str):
        self.nota_deseada = val
        await self._actualizar_desde_lista_state()
        self._recalcular()

    @rx.event
    async def set_modo_dificultad(self, modo: str):
        self.modo_dificultad = modo
        if modo == "rutina":
            await self._actualizar_desde_lista_state()
        self._recalcular()

    @rx.event
    async def seleccionar_rutina_por_etiqueta(self, etiqueta: str):
        lista_state = await self.get_state(ListaRutinasState)
        for r in list(lista_state.rutinas):
            esperada = f"{r.nombre} (D: {r.dificultad})"
            if etiqueta == esperada or str(r.id) == etiqueta:
                self.rutina_seleccionada_id = str(r.id)
                self.dificultad_rutina_seleccionada = float(r.dificultad or 0.0)
                break
        self._recalcular()

    @rx.event
    def set_dificultad_manual(self, val: str):
        self.dificultad_manual = val
        self._recalcular()

    @rx.event
    def set_criterio_orden(self, criterio: str):
        if criterio in ("E", "ToF"):
            self.criterio_orden = criterio
            self._ordenar_y_guardar()

    def _ordenar_y_guardar(self):
        ordenadas = list(self.opciones_desglose)
        if self.criterio_orden == "ToF":
            ordenadas.sort(key=lambda op: (op.tof, op.ejecucion), reverse=True)
        else:
            ordenadas.sort(key=lambda op: (op.ejecucion, op.tof), reverse=True)
        self.opciones_desglose = ordenadas

    def _recalcular(self):
        COMBINACION = 15      # *Cambiar este valor para la cantidad de combinaciones 
        self.opciones_desglose = []
        self.mensaje_aviso = ""

        texto = (self.nota_deseada or "").strip()
        if not texto:
            return

        try:
            objetivo = float(texto)
        except ValueError:
            self.mensaje_aviso = "Ingresa una nota final numérica válida."
            return

        dif = self.dificultad_activa
        restante = objetivo - dif

        if restante <= 0:
            self.mensaje_aviso = (
                "La nota final deseada debe ser mayor que la dificultad actual."
            )
            return

        combinaciones: list[OpcionDesglose] = []
        hd_candidatos = [9.50, 9.00, 8.50, 8.00, 7.50]
        e_candidatos = [18.00, 17.60, 17.20, 16.70, 16.50, 15.80, 15.00, 14.00, 13.00]

        for hd in hd_candidatos:
            for e in e_candidatos:
                tof = restante - (e + hd)
                if 0.0 <= e <= 20.0 and 0.0 <= hd <= 10.0 and 10.0 <= tof <= 22.0:
                    e_r = round(e, 2)
                    hd_r = round(hd, 2)
                    tof_r = round(tof, 2)
                    total_r = round(dif + e_r + hd_r + tof_r, 4)

                    duplicada = any(
                        c.ejecucion == e_r and c.tof == tof_r and c.horizontal == hd_r
                        for c in combinaciones
                    )
                    if not duplicada:
                        combinaciones.append(
                            OpcionDesglose(
                                ejecucion=e_r,
                                tof=tof_r,
                                horizontal=hd_r,
                                total=total_r,
                            )
                        )
                        if len(combinaciones) >= COMBINACION:
                            break
            if len(combinaciones) >= COMBINACION:
                break

        if not combinaciones:
            tof_base = 15.0
            rem = restante - tof_base
            if rem > 0:
                hd_ajustado = round(min(9.5, max(0.0, rem * 0.35)), 2)
                e_ajustado = round(rem - hd_ajustado, 2)
                if 0.0 <= e_ajustado <= 20.0 and 0.0 <= hd_ajustado <= 10.0:
                    combinaciones.append(
                        OpcionDesglose(
                            ejecucion=e_ajustado,
                            tof=round(tof_base, 2),
                            horizontal=hd_ajustado,
                            total=round(dif + e_ajustado + hd_ajustado + tof_base, 2),
                        )
                    )

        if not combinaciones:
            self.mensaje_aviso = (
                "No se encontraron combinaciones válidas con los rangos esperados."
            )
            return

        self.opciones_desglose = combinaciones
        self._ordenar_y_guardar()