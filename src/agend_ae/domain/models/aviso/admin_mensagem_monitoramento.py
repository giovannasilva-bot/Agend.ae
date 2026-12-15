from dataclasses import dataclass, field

from .alerta_monitoramento import Admin
from .mensagem_monitoramento import MensagemMonitoramento


@dataclass(kw_only=True)
class Admin_MensagemMonitoramento:
    """Classe associativa que controla o status de leitura individual por Admin."""

    admin: Admin
    mensagem_monitoramento: MensagemMonitoramento
    lida: bool = field(default=False)

    def marcar_como_lida(self) -> None:
        self.lida = True
