from enum import StrEnum


# StrEnum faz cada membro se comportar como texto: StatusAgenda.ATIVA == "ATIVA"
# e str(StatusAgenda.ATIVA) devolve "ATIVA", sem precisar de .value
class StatusAgenda(StrEnum):
    """Enumeração que define os estados operacionais válidos de uma Agenda, usada como
    tipo do atributo status.
    """

    # Estado inicial de toda agenda: aceita alterações e gera alertas normalmente
    ATIVA = "ATIVA"

    # Modo somente leitura: bloqueia alterações nos quadros e novos alertas de
    # acúmulo até que a agenda seja reativada
    ARQUIVADA = "ARQUIVADA"
