from dataclasses import dataclass, field
from datetime import datetime

from .nivel_acesso import NivelAcesso
from .usuario import Usuario

# ---------------------------
# Classes Externas
# Modeladas assim devido ao desenvolvimento paralelo
# Permanecerão apenas enquanto a integração não for realizada.


@dataclass(kw_only=True)
class TimestampMixin:
    """Classe auxiliar para simular relação, será removida posteriormente"""

    data_criacao: datetime
    data_atualizacao: datetime | None


@dataclass
class HAdmin:
    """Classe auxiliar para simular relação, será removida posteriormente"""


# ----------------------------


@dataclass(kw_only=True)
class Admin(Usuario, TimestampMixin):
    """Classe para modelar Admins no sistema, aqueles responsáveis por
    moderar a plataforma e consultar métricas.
    """

    ultimo_acesso: datetime | None = field(default=None)
    nivel_acesso: NivelAcesso
    historico: HAdmin
