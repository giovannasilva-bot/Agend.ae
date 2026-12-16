"""Models do domínio de Agenda."""

from .status_agenda import StatusAgenda

# Classes públicas do pacote. Listá-las aqui também mostra ao ruff que o import
# acima é uma reexportação, e não um import sem uso
__all__ = [
    "StatusAgenda",
]