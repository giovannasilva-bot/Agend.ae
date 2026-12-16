from enum import Enum


class Prioridade(Enum):
    """Níveis de urgência de uma tarefa."""

    BAIXA = "BAIXA"
    MEDIA = "MEDIA"
    ALTA = "ALTA"
    CRITICA = "CRITICA"
