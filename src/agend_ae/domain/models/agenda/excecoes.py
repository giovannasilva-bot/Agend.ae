class AgendaError(Exception):
    """Erro base do domínio de Agenda."""


class AgendaArquivadaError(AgendaError):
    """Levantada quando há tentativa de alteração dos quadros de uma agenda arquivada."""


class TransicaoStatusInvalidaError(AgendaError):
    """Levantada quando há tentativa de alteração do status de uma agenda
    para um status no qual ela já se encontra.
    """


class UltimoQuadroError(AgendaError):
    """Levantada quando há tentativa de remoção do último quadro de uma agenda."""
