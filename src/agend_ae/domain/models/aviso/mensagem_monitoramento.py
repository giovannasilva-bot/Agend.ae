from dataclasses import dataclass
from datetime import datetime

from .alerta import Alerta
from .alerta_monitoramento import AlertaMonitoramento


# ---------------------------
# Classes Externas: Estão modeladas assim enquanto não há desenvolvimento delas.
@dataclass
class LogAdmin:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    id: int | None
    acao: str
    data_hora: datetime


# ----------------------------


@dataclass(kw_only=True)
class MensagemMonitoramento(Alerta):
    """Representa cada disparo gerado quando uma permissão monitorada é executada."""

    alerta_monitoramento: AlertaMonitoramento
    log_admin: LogAdmin
