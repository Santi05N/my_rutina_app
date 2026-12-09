import uuid
import reflex as rx
from ..db.mongo import cargar_ejercicios_db, guardar_ejercicios_db
from ..models import RegistroEjercicio, TipoEjercicio
from .auth_state import AuthState
from datetime import date


def _calcular_nota_final(
    dificultad: float,
    tof: float,
    horizontal: float,
    ejecucion: float,
) -> float:
    return round(dificultad + tof + horizontal + ejecucion, 2)


def _serializar_registro(reg: RegistroEjercicio) -> dict:
    data = reg.model_dump() if hasattr(reg, "model_dump") else dict(reg)
    dificultad = float(data.get("dificultad", 0.0) or 0.0)
    tof = float(data.get("tof", 0.0) or 0.0)
    horizontal = float(data.get("horizontal", 0.0) or 0.0)
    ejecucion = float(data.get("ejecucion", 0.0) or 0.0)
    nota_final = _calcular_nota_final(dificultad, tof, horizontal, ejecucion)
    return {
        "id": str(data.get("id", "")),
        "fecha": str(data.get("fecha", "")),
        "elementos": int(data.get("elementos", 0) or 0),
        "dificultad": dificultad,
        "tof": tof,
        "horizontal": horizontal,
        "ejecucion": ejecucion,
        "nota_final": nota_final,
        "comentarios": str(data.get("comentarios", "")),
    }


def _serializar_tipo(tipo: TipoEjercicio) -> dict:
    registros_raw = list(tipo.registros) if tipo.registros is not None else []
    return {
        "id": str(tipo.id),
        "nombre": str(tipo.nombre),
        "registros": [
            _serializar_registro(r)
            if isinstance(r, RegistroEjercicio)
            else _serializar_registro(RegistroEjercicio(**dict(r)))
            for r in registros_raw
        ],
    }


class EjerciciosState(rx.State):
    tipos_ejercicio: list[TipoEjercicio] = []
    vista_ejercicios_actual: str = "lista_tipos"  # "lista_tipos" | "lista_fechas" | "individual"
    tipo_activo_id: str = ""
    registro_activo_id: str = ""

    # Campos para crear nuevo tipo o nuevo registro
    nuevo_tipo_nombre: str = ""
    nueva_fecha: str = str(date.today)

    # Campos editables de la vista individual
    edit_fecha: str = ""
    edit_elementos: str = "0"
    edit_dificultad: str = "0.0"
    edit_tof: str = "0.0"
    edit_horizontal: str = "0.0"
    edit_ejecucion: str = "0.0"
    edit_comentarios: str = ""


    @rx.event
    async def borrar_ejercicio(self):
        for idx, r in enumerate(self.registros_tipo_activo):
            if str(r.id) == self.registro_activo_id:
                self.registros_tipo_activo.pop(idx)
                await self.guardar_ejercicios_en_bd()


    @rx.var
    def tipo_activo(self) -> TipoEjercicio | None:
        for t in self.tipos_ejercicio:
            if str(t.id) == self.tipo_activo_id:
                return t
        return None

    @rx.var
    def registros_tipo_activo(self) -> list[RegistroEjercicio]:
        actual = self.tipo_activo
        if actual is None:
            return []
        return list(actual.registros)

    @rx.var
    def registro_activo(self) -> RegistroEjercicio | None:
        for r in self.registros_tipo_activo:
            if str(r.id) == self.registro_activo_id:
                return r
        return None

    def _cargar_campos_individuales(self, reg: RegistroEjercicio | None):
        if reg is None:
            self.edit_fecha = ""
            self.edit_elementos = "0"
            self.edit_dificultad = "0.0"
            self.edit_tof = "0.0"
            self.edit_horizontal = "0.0"
            self.edit_ejecucion = "0.0"
            self.edit_comentarios = ""
            return
        self.edit_fecha = str(reg.fecha)
        self.edit_elementos = str(reg.elementos)
        self.edit_dificultad = str(reg.dificultad)
        self.edit_tof = str(reg.tof)
        self.edit_horizontal = str(reg.horizontal)
        self.edit_ejecucion = str(reg.ejecucion)
        self.edit_comentarios = str(reg.comentarios)

    @rx.event
    async def cargar_ejercicios(self):
        auth = await self.get_state(AuthState)
        if not auth.autenticado or not auth.usuario_actual:
            self.tipos_ejercicio = []
            return

        datos = await cargar_ejercicios_db(auth.usuario_actual)
        cargados: list[TipoEjercicio] = []
        for item in datos:
            if isinstance(item, dict):
                data = dict(item)
                regs_limpios: list[RegistroEjercicio] = []
                for r in data.get("registros", []):
                    if isinstance(r, dict):
                        regs_limpios.append(RegistroEjercicio(**dict(r)))
                data["registros"] = regs_limpios
                cargados.append(TipoEjercicio(**data))

        self.tipos_ejercicio = cargados

    async def guardar_ejercicios_en_bd(self):
        auth = await self.get_state(AuthState)
        if not auth.autenticado or not auth.usuario_actual:
            return

        payload = [_serializar_tipo(t) for t in list(self.tipos_ejercicio)]
        await guardar_ejercicios_db(auth.usuario_actual, payload)

    @rx.event
    def set_nuevo_tipo_nombre(self, val: str):
        self.nuevo_tipo_nombre = val

    @rx.event
    def set_nueva_fecha(self, val: str):
        self.nueva_fecha = val

    @rx.event
    def set_edit_fecha(self, val: str):
        self.edit_fecha = val

    @rx.event
    def set_edit_elementos(self, val: str):
        self.edit_elementos = val

    @rx.event
    def set_edit_dificultad(self, val: str):
        self.edit_dificultad = val

    @rx.event
    def set_edit_tof(self, val: str):
        self.edit_tof = val

    @rx.event
    def set_edit_horizontal(self, val: str):
        self.edit_horizontal = val

    @rx.event
    def set_edit_ejecucion(self, val: str):
        self.edit_ejecucion = val   

    @rx.event
    def set_edit_comentarios(self, val: str):
        self.edit_comentarios = val

    @rx.event
    async def agregar_tipo_ejercicio(self):
        nombre = self.nuevo_tipo_nombre.strip()
        if not nombre:
            return

        nuevo = TipoEjercicio(
            id=str(uuid.uuid4()),
            nombre=nombre,
            registros=[],
        )
        self.tipos_ejercicio.append(nuevo)
        self.nuevo_tipo_nombre = ""
        await self.guardar_ejercicios_en_bd()

    @rx.event
    def abrir_tipo_ejercicio(self, tipo_id: str):
        self.tipo_activo_id = str(tipo_id)
        self.vista_ejercicios_actual = "lista_fechas"

    @rx.event
    async def agregar_registro_fecha(self):
        if not self.tipo_activo_id:
            return
        fecha = self.nueva_fecha.strip()
        if not fecha:
            return

        nuevo_reg = RegistroEjercicio(
            id=str(uuid.uuid4()),
            fecha=fecha,
            elementos=0,
            dificultad=0.0,
            tof=0.0,
            horizontal=0.0,
            comentarios="",
        )

        for idx, tipo in enumerate(self.tipos_ejercicio):
            if str(tipo.id) == self.tipo_activo_id:
                actualizados = list(tipo.registros)
                actualizados.append(nuevo_reg)
                self.tipos_ejercicio[idx] = TipoEjercicio(
                    id=tipo.id,
                    nombre=tipo.nombre,
                    registros=actualizados,
                )
                break

        self.nueva_fecha = ""
        await self.guardar_ejercicios_en_bd()

    @rx.event
    def abrir_ejercicio_individual(self, registro_id: str):
        self.registro_activo_id = str(registro_id)
        self._cargar_campos_individuales(self.registro_activo)
        self.vista_ejercicios_actual = "individual"

    def _aplicar_edicion_en_memoria(self):
        if not self.tipo_activo_id or not self.registro_activo_id:
            return

        try:
            elementos_val = int(self.edit_elementos.strip() or "0")
        except ValueError:
            elementos_val = 0

        try:
            dificultad_val = float(self.edit_dificultad.strip() or "0.0")
        except ValueError:
            dificultad_val = 0.0

        try:
            tof_val = float(self.edit_tof.strip() or "0.0")
        except ValueError:
            tof_val = 0.0

        try:
            horizontal_val = float(self.edit_horizontal.strip() or "0.0")
        except ValueError:
            horizontal_val = 0.0

        try:
            ejecucion_val = float(self.edit_ejecucion.strip() or "0.0")
        except ValueError:
            ejecucion_val = 0.0

        for idx_t, tipo in enumerate(self.tipos_ejercicio):
            if str(tipo.id) == self.tipo_activo_id:
                nuevos_regs: list[RegistroEjercicio] = []
                for reg in tipo.registros:
                    if str(reg.id) == self.registro_activo_id:
                        nuevos_regs.append(
                            RegistroEjercicio(
                                id=reg.id,
                                fecha=self.edit_fecha.strip() or reg.fecha,
                                elementos=elementos_val,
                                dificultad=dificultad_val,
                                tof=tof_val,
                                horizontal=horizontal_val,
                                ejecucion=ejecucion_val,
                                nota_final=_calcular_nota_final(dificultad_val, tof_val, horizontal_val, ejecucion_val),
                                comentarios=self.edit_comentarios,
                            )
                        )
                    else:
                        nuevos_regs.append(reg)

                self.tipos_ejercicio[idx_t] = TipoEjercicio(
                    id=tipo.id,
                    nombre=tipo.nombre,
                    registros=nuevos_regs,
                )
                break

    @rx.event
    async def guardar_ejercicio_individual(self):
        self._aplicar_edicion_en_memoria()
        await self.guardar_ejercicios_en_bd()

    @rx.event
    async def atras_desde_individual(self):
        self._aplicar_edicion_en_memoria()
        await self.guardar_ejercicios_en_bd()
        self.vista_ejercicios_actual = "lista_fechas"

    @rx.event
    async def atras_desde_lista_fechas(self):
        await self.guardar_ejercicios_en_bd()
        self.vista_ejercicios_actual = "lista_tipos"

    @rx.var
    def edit_nota_final(self) -> float:
        try:
            dif = float(self.edit_dificultad.strip() or "0.0")
        except ValueError:
            dif = 0.0
        try:
            tof = float(self.edit_tof.strip() or "0.0")
        except ValueError:
            tof = 0.0
        try:
            hor = float(self.edit_horizontal.strip() or "0.0")
        except ValueError:
            hor = 0.0
        try:
            eje = float(self.edit_ejecucion.strip() or "0.0")
        except ValueError:
            eje = 0.0
        return _calcular_nota_final(dif, tof, hor, eje)

    @rx.var
    def nota_mas_alta(self) -> float:
        maxima: float | None = None
        for tipo in self.tipos_ejercicio:
            for reg in tipo.registros:
                nota = _calcular_nota_final(
                    float(reg.dificultad or 0.0),
                    float(reg.tof or 0.0),
                    float(reg.horizontal or 0.0),
                    float(reg.ejecucion or 0.0),
                )
                if maxima is None or nota > maxima:
                    maxima = nota
        return maxima if maxima is not None else 0.0