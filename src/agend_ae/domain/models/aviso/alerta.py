from abc import ABC
from dataclasses import dataclass, field
from enum import Enum

from .aviso import Aviso


# ---------------------------
# Classes Externas: Estão modeladas assim enquanto não há desenvolvimento delas.
class Prioridade(Enum):
    """Enumeração auxiliar para simular relação, será removida posteriormente."""

    BAIXA = "BAIXA"
    MEDIA = "MEDIA"
    ALTA = "ALTA"
    CRITICA = "CRITICA"


# ----------------------------


@dataclass(kw_only=True)
class Alerta(Aviso, ABC):
    """Classe abstrata que representa avisos automáticos gerados pelo sistema."""

    prioridade: Prioridade
    lida: bool = field(default=False)

    def __post_init__(self) -> None:
        super().__post_init__()
        if type(self) is Alerta:
            raise TypeError("Alerta é abstrata e não pode ser instanciada")

    def marcar_como_lida(self) -> None:
        self.lida = True
