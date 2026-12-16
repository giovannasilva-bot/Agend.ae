"""Models do domínio de Agenda."""

from .excecoes import (AgendaError, AgendaArquivadaError,
    TransicaoStatusInvalidaError, UltimoQuadroError)
from .prioridade import Prioridade
from .quadro import Quadro
from .status_agenda import StatusAgenda
from .tarefa import Tarefa

# Classes públicas do pacote. Listá-las aqui também mostra ao ruff que os imports
# acima são reexportações, e não imports sem uso
__all__ = [
    "AgendaError",
    "AgendaArquivadaError",
    "TransicaoStatusInvalidaError",
    "UltimoQuadroError",
    "Prioridade",
    "Quadro",
    "StatusAgenda",
    "Tarefa",
]