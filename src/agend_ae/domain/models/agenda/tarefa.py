from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from .prioridade import Prioridade

if TYPE_CHECKING:
    from .quadro import Quadro


@dataclass(kw_only=True, eq=False)
class Tarefa:
    """Classe concreta que representa uma atividade a ser realizada.

    Uma tarefa pode gerar avisos (AlertaNormal e Lembrete).
    """

    id: int | None = field(default=None)
    quadro_id: int
    ordem: int
    titulo: str
    descricao: str | None = field(default=None)
    cor: str | None = field(default=None)
    imagem_capa: str | None = field(default=None)
    prioridade: Prioridade
    data_limite: datetime
    concluida: bool = field(default=False)
    data_criacao: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    data_atualizacao: datetime | None = field(default=None)
    _quadro: Quadro | None = field(default=None, init=False, repr=False)
