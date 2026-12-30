"""Models do domínio de histórico."""

from .h_admin import HAdmin
from .h_cliente import HCliente
from .historico import Historico

__all__ = [
    "HAdmin",
    "HCliente",
    "Historico",
]