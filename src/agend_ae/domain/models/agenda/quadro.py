from dataclasses import dataclass, field
from datetime import datetime, timezone

from .tarefa import Tarefa


@dataclass(kw_only=True, eq=False)
class Quadro:
    """Classe concreta que representa a coluna que organiza as tarefas."""

    id: int | None = field(default=None)
    agenda_id: int
    ordem: int
    titulo: str
    descricao: str | None = field(default=None)
    cor: str | None = field(default=None)
    imagem_capa: str | None = field(default=None)
    data_criacao: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    data_atualizacao: datetime | None = field(default=None)
    # Cada quadro recebe a sua própria lista.
    _tarefas: list[Tarefa] = field(default_factory=list, init=False, repr=False)
