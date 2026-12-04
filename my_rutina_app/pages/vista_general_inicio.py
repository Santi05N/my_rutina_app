import reflex as rx
from .vista_inicio import vista_inicio
from .vista_calcular_notas import vista_calcular_notas
from ..states.inicio_state import InicioState

def vista_general_inicio() -> rx.Component:
    return rx.match(
        InicioState.subvista_inicio,
        ("panel", vista_inicio()),
        ("calcular_notas", vista_calcular_notas()),
    )