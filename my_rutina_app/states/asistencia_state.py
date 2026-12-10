import calendar
from datetime import date
import reflex as rx
from ..db.mongo import cargar_asistencias_db, guardar_asistencias_db
from .auth_state import AuthState


_MESES_ES = [
    "",
    "Enero",
    "Febrero",
    "Marzo",
    "Abril",
    "Mayo",
    "Junio",
    "Julio",
    "Agosto",
    "Septiembre",
    "Octubre",
    "Noviembre",
    "Diciembre",
]


class AsistenciaState(rx.State):
    asistencias: list[str] = []
    mes_mostrado: int = date.today().month
    anio_mostrado: int = date.today().year
    cargando: bool = False

    @rx.var
    def fecha_hoy(self) -> str:
        return date.today().isoformat()

    @rx.var
    def asistio_hoy(self) -> bool:
        return self.fecha_hoy in self.asistencias

    @rx.var
    def titulo_mes(self) -> str:
        nombre_mes = _MESES_ES[self.mes_mostrado] if 1 <= self.mes_mostrado <= 12 else ""
        return f"{nombre_mes} {self.anio_mostrado}"

    @rx.var
    def total_asistencias(self) -> int:
        return len(self.asistencias)

    @rx.var
    def dias_calendario(self) -> list[dict[str, str | bool]]:
        cal = calendar.Calendar(firstweekday=0)
        asistencias_set = set(self.asistencias)
        hoy_iso = self.fecha_hoy
        celdas: list[dict[str, str | bool]] = []

        for dia in cal.itermonthdays(self.anio_mostrado, self.mes_mostrado):
            if dia == 0:
                celdas.append(
                    {
                        "dia": "",
                        "fecha": "",
                        "es_hoy": False,
                        "asistio": False,
                        "es_pasado": False,
                    }
                )
            else:
                fecha_iso = date(self.anio_mostrado, self.mes_mostrado, dia).isoformat()
                celdas.append(
                    {
                        "dia": str(dia),
                        "fecha": fecha_iso,
                        "es_hoy": fecha_iso == hoy_iso,
                        "asistio": fecha_iso in asistencias_set,
                        "es_pasado": fecha_iso < hoy_iso,
                    }
                )
        return celdas

    @rx.event
    async def cargar_asistencias(self):
        auth = await self.get_state(AuthState)
        if not auth.autenticado or not auth.usuario_actual:
            self.asistencias = []
            return

        self.cargando = True
        try:
            datos = await cargar_asistencias_db(auth.usuario_actual)
            limpias = sorted({str(f) for f in datos if f})
            self.asistencias = limpias
        finally:
            self.cargando = False

    @rx.event
    async def toggle_asistencia_hoy(self, marcado: bool):
        auth = await self.get_state(AuthState)
        if not auth.autenticado or not auth.usuario_actual:
            return

        hoy = self.fecha_hoy
        actuales = set(self.asistencias)
        if marcado:
            actuales.add(hoy)
        else:
            actuales.discard(hoy)

        nuevas = sorted(actuales)
        self.asistencias = nuevas
        await guardar_asistencias_db(auth.usuario_actual, nuevas)

    @rx.event
    def mes_anterior(self):
        if self.mes_mostrado == 1:
            self.mes_mostrado = 12
            self.anio_mostrado -= 1
        else:
            self.mes_mostrado -= 1

    @rx.event
    def mes_siguiente(self):
        if self.mes_mostrado == 12:
            self.mes_mostrado = 1
            self.anio_mostrado += 1
        else:
            self.mes_mostrado += 1
