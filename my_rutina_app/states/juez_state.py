import reflex as rx


_COLORES_BOTONES = [
    "#16a34a",  # Verde intenso (0)
    "#65a30d",  # Verde lima (1)
    "#eab308",  # Amarillo (2)
    "#f97316",  # Naranja (3)
    "#ef4444",  # Rojo claro (4 / 5)
    "#b91c1c",  # Rojo intenso (5 / 10)
]


class JuezState(rx.State):
    valores: list[str] = [""] * 11
    indice_actual: int = 0

    @rx.var
    def completo(self) -> bool:
        return self.indice_actual >= 11

    @rx.var
    def opciones_actuales(self) -> list[dict[str, str]]:
        if self.indice_actual == 10:
            numeros = [0, 1, 2, 3, 5, 10]
        else:
            numeros = [0, 1, 2, 3, 4, 5]

        return [
            {"valor": str(num), "color": color}
            for num, color in zip(numeros, _COLORES_BOTONES)
        ]

    @rx.var
    def nota_final(self) -> float:
        suma = sum(int(v) for v in self.valores if v != "")
        return round((100 - suma) / 10, 1)

    @rx.event
    def seleccionar_cuadro(self, indice: int):
        if 0 <= indice < 11:
            self.indice_actual = indice

    @rx.event
    def seleccionar_numero(self, valor: str):
        if self.indice_actual >= 11:
            return
        nuevos = list(self.valores)
        nuevos[self.indice_actual] = str(valor)
        self.valores = nuevos

        siguiente = next(
            (i for i in range(self.indice_actual + 1, 11) if nuevos[i] == ""),
            None,
        )
        if siguiente is None:
            siguiente = next((i for i in range(11) if nuevos[i] == ""), 11)
        self.indice_actual = siguiente

    @rx.event
    def corregir_anterior(self):
        if self.indice_actual <= 0:
            return
        nuevo_indice = self.indice_actual - 1
        nuevos = list(self.valores)
        nuevos[nuevo_indice] = ""
        self.valores = nuevos
        self.indice_actual = nuevo_indice

    @rx.event
    def reiniciar(self):
        self.valores = [""] * 11
        self.indice_actual = 0
