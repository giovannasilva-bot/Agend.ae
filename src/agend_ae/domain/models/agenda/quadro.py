from dataclasses import dataclass, field
from datetime import UTC, datetime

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
    data_criacao: datetime = field(default_factory=lambda: datetime.now(UTC))
    data_atualizacao: datetime | None = field(default=None)
    # Cada quadro recebe a sua própria lista.
    _tarefas: list[Tarefa] = field(default_factory=list, init=False, repr=False)

    def __setattr__(self, nome: str, valor: object) -> None:
        if nome == "ordem" and isinstance(valor, int) and valor < 1:
            raise ValueError("A ordem deve ser maior ou igual a 1")
        super().__setattr__(nome, valor)

    def listar_tarefas(self) -> list[Tarefa]:
        """Retorna as tarefas do quadro, ordenadas por `ordem`."""
        return sorted(self._tarefas, key=lambda tarefa: tarefa.ordem)

    def adicionar_tarefa(self, tarefa: Tarefa) -> None:
        """Associa uma tarefa a este quadro.

        Raises:
            ValueError: se o quadro não tem id, se a tarefa já está neste
                quadro, se pertence a outro (use `Tarefa.mover_para`) ou se
                o `quadro_id` dela difere do id deste quadro.
        """
        if self.id is None:
            raise ValueError("O quadro precisa ter id para receber tarefas")
        if tarefa in self._tarefas:
            raise ValueError("A tarefa já pertence a este quadro")
        if tarefa._quadro is not None:
            raise ValueError("A tarefa já pertence a outro quadro")
        if tarefa.quadro_id != self.id:
            raise ValueError(
                "O quadro_id da tarefa difere do id do quadro; use mover_para"
            )
        self._tarefas.append(tarefa)
        tarefa._quadro = self

    def remover_tarefa(self, tarefa: Tarefa) -> None:
        """Desvincula a tarefa deste quadro.

        Raises:
            ValueError: se a tarefa não pertence a este quadro.
        """
        if tarefa not in self._tarefas:
            raise ValueError("A tarefa não pertence a este quadro")
        self._tarefas.remove(tarefa)
        tarefa._quadro = None

    def reordenar(self, nova_ordem: int) -> None:
        """Atualiza a posição do quadro na agenda.

        Raises:
            ValueError: se `nova_ordem` for menor que 1.
        """
        self.ordem = nova_ordem