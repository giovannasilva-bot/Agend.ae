from abc import ABC
from dataclasses import dataclass
from datetime import datetime

from agend_ae.domain.models.log.tipo_acao import TipoAcao


@dataclass(frozen=True, kw_only=True)
class Log(ABC):
    """Representa a estrutura base dos registros de log."""

    id: int | None
    data_hora: datetime
    acao: TipoAcao
    descricao: str
    ip_origem: str
    status_sucesso: bool
    severidade: str
