"""Models do domínio de Agenda."""

from .banner import Banner
from .excecoes import (
    AgendaArquivadaError,
    AgendaError,
    TransicaoStatusInvalidaError,
    UltimoQuadroError,
)
from .prioridade import Prioridade
from .quadro import Quadro
from .status_agenda import StatusAgenda
from .tarefa import Tarefa

# Classes públicas do pacote. Listá-las aqui também mostra ao ruff que os imports
# acima são reexportações, e não imports sem uso
__all__ = [
    "AgendaArquivadaError",
    "AgendaError",
    "Banner",
    "Prioridade",
    "Quadro",
    "StatusAgenda",
    "Tarefa",
    "TransicaoStatusInvalidaError",
    "UltimoQuadroError",
]
