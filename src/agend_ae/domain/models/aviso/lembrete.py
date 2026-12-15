from dataclasses import dataclass, field
from datetime import datetime, timedelta

from .aviso import Aviso

# ---------------------------
# Classes Externas: Estão modeladas assim enquanto não há desenvolvimento delas.


@dataclass(kw_only=True)
class Tarefa:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    id: int | None = field(default=None)
    titulo: str
    data_limite: datetime


# ----------------------------
@dataclass(kw_only=True)
class Lembrete(Aviso):
    """Classe concreta que representa avisos personalizados e programados pelo Cliente."""

    tarefa: Tarefa
    antecedencia_horas: int
    data_envio: datetime = field(init=False)

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.antecedencia_horas <= 0 or self.antecedencia_horas > 24:
            raise ValueError(
                "As horas de antecedência precisam ser maiores que 0 e até 24 horas."
            )
        self.data_envio = self.calcular_horario_envio()

    def calcular_horario_envio(self) -> datetime:
        return self.tarefa.data_limite - timedelta(hours=self.antecedencia_horas)
