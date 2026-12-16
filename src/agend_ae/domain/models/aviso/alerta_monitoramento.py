from dataclasses import dataclass, field
from datetime import datetime


# ---------------------------
# Classes Externas: Estão modeladas assim enquanto não há desenvolvimento delas.
@dataclass
class Permissao:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    id: int | None
    nome: str


@dataclass
class Admin:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    id: int | None
    nome: str
    email: str


# ----------------------------


@dataclass(kw_only=True)
class AlertaMonitoramento:
    """Representa a regra de vigilância vinculada a uma Permissão e aos Admins inscritos."""

    id: int | None
    descricao: str
    permissao: Permissao
    data_criacao: datetime = field(default_factory=datetime.now)
    admins_inscritos: list[Admin] = field(default_factory=list)

    def notificar_admins(self) -> None:
        """Aguardando integração com o serviço Observer de LogAdmin."""
        raise NotImplementedError("Notificação de admins pendente de integração.")
