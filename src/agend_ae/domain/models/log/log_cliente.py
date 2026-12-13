from dataclasses import dataclass

from agend_ae.domain.models.log.log import Log


@dataclass(frozen=True, kw_only=True)
class LogCliente(Log):
    """Representa um registro de ação realizada por um cliente."""

    entidade_afetada: str
    entidade_id: int
