from dataclasses import dataclass
from datetime import datetime

from .alerta import Alerta


# ---------------------------
# Classes Externas: Estão modeladas assim enquanto não há desenvolvimento delas.
@dataclass
class Tarefa:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    id: int | None
    titulo: str
    data_limite: datetime


# ----------------------------


@dataclass(kw_only=True)
class AlertaNormal(Alerta):
    """Representa o alerta individual gerado quando uma tarefa vence sem ser concluída."""

    tarefa: Tarefa
