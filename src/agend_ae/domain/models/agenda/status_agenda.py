from enum import StrEnum


class StatusAgenda(StrEnum):
    """Enumeração que define os estados operacionais válidos de uma Agenda."""

    ATIVA = "ATIVA"
    ARQUIVADA = "ARQUIVADA"
