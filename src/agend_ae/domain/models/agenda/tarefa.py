from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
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
    data_criacao: datetime = field(default_factory=lambda: datetime.now(UTC))
    data_atualizacao: datetime | None = field(default=None)
    _quadro: Quadro | None = field(default=None, init=False, repr=False)

    def __setattr__(self, nome: str, valor: object) -> None:
        if nome == "ordem" and isinstance(valor, int) and valor < 1:
            raise ValueError("A ordem deve ser maior ou igual a 1")
        if (
            nome == "quadro_id"
            and getattr(self, "_quadro", None) is not None
            and valor != self.quadro_id
        ):
            raise ValueError("Use mover_para para trocar a tarefa de quadro")
        super().__setattr__(nome, valor)

    def concluir(self) -> None:
        """Marca a tarefa como concluída."""
        self.concluida = True

    def reabrir(self) -> None:
        """Marca a tarefa como não concluída."""
        self.concluida = False

    def mover_para(self, quadro: Quadro) -> None:
        """Transfere a tarefa para outro quadro.

        Se a transferência falhar, a tarefa continua no quadro de origem.

        Raises:
            ValueError: se o destino não tem id, se a tarefa já está no
                destino ou se o destino recusar a tarefa.
        """
        if quadro.id is None:
            raise ValueError("O quadro de destino precisa ter id")
        origem = self._quadro
        if origem is not None and (quadro is origem or quadro.id == self.quadro_id):
            raise ValueError("A tarefa já pertence a este quadro")
        quadro_id_anterior = self.quadro_id
        if origem is not None:
            origem.remover_tarefa(self)
        self.quadro_id = quadro.id
        try:
            quadro.adicionar_tarefa(self)
        except ValueError:
            self.quadro_id = quadro_id_anterior
            if origem is not None:
                origem.adicionar_tarefa(self)
            raise

    def esta_vencida(self) -> bool:
        """Indica se o prazo expirou e a tarefa ainda não foi concluída."""
        limite = self.data_limite
        if limite.tzinfo is None:
            limite = limite.replace(tzinfo=UTC)
        return not self.concluida and limite < datetime.now(UTC)
