from abc import ABC
from dataclasses import dataclass, field
from datetime import datetime

# ---------------------------
# Classes Externas: Estão modeladas assim enquanto não há desenvolvimento delas.


@dataclass(kw_only=True)
class TimestampMixin:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    data_criacao: datetime
    data_atualizacao: datetime | None = field(default=None)


# ----------------------------


@dataclass(kw_only=True)
class Aviso(TimestampMixin, ABC):
    """Classe abstrata base para modelar os avisos no sistema."""

    id: int | None = field(default=None)
    mensagem: str

    def __post_init__(self) -> None:
        if type(self) is Aviso:
            raise TypeError("Aviso é abstrata e não pode ser instanciada")
