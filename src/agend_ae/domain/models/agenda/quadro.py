from dataclasses import dataclass, field
from datetime import datetime

from .banner import Banner
from .tarefa import Tarefa


class TimestampMixin:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    data_criacao: datetime
    data_atualizacao: datetime | None = field(default=None)


_ATRIBUTO_AUSENTE = object()


@dataclass(kw_only=True, eq=False, init=False)
class Quadro(Banner, TimestampMixin):
    """Representa uma coluna responsável por organizar tarefas."""

    id: int | None = field(default=None)
    agenda_id: int
    ordem: int

    _tarefas: list[Tarefa] = field(
        default_factory=list,
        init=False,
        repr=False,
    )

    def __init__(
        self,
        *,
        id: int | None = None,
        agenda_id: int,
        ordem: int,
        titulo: str,
        descricao: str | None = None,
        cor: str,
        imagem_capa: str | None = None,
    ) -> None:
        super().__init__(
            titulo=titulo,
            descricao=descricao,
            cor=cor,
            imagem_capa=imagem_capa,
        )

        self.id = id
        self.agenda_id = agenda_id
        self.ordem = ordem
        self._tarefas = []

    def __setattr__(self, nome: str, valor: object) -> None:
        """Valida atributos que possuem restrições de domínio."""

        if nome == "id":
            if valor is not None:
                if isinstance(valor, bool) or not isinstance(valor, int):
                    raise TypeError("id deve ser um número inteiro ou None.")

                if valor < 1:
                    raise ValueError("id deve ser maior ou igual a 1.")

            id_atual = getattr(self, "id", None)

            if id_atual is not None and valor != id_atual:
                raise ValueError("O id de um quadro persistido é imutável.")

        elif nome in {"agenda_id", "ordem"}:
            if isinstance(valor, bool) or not isinstance(valor, int):
                raise TypeError(f"{nome} deve ser um número inteiro.")

            if valor < 1:
                raise ValueError(f"{nome} deve ser maior ou igual a 1.")

        super().__setattr__(nome, valor)

    def listar_tarefas(self) -> list[Tarefa]:
        """Retorna uma cópia das tarefas ordenadas por posição."""

        return sorted(
            self._tarefas,
            key=lambda tarefa: tarefa.ordem,
        )

    def adicionar_tarefa(self, tarefa: Tarefa) -> None:
        """Associa uma tarefa ao quadro."""

        if not isinstance(tarefa, Tarefa):
            raise TypeError("O objeto informado deve ser uma Tarefa.")

        if self.id is None:
            raise ValueError("O quadro precisa ter id para receber tarefas.")

        if any(item is tarefa for item in self._tarefas):
            raise ValueError("A tarefa já pertence a este quadro.")

        if tarefa._quadro is not None:
            raise ValueError("A tarefa já pertence a outro quadro.")

        if tarefa.quadro_id != self.id:
            raise ValueError(
                "O quadro_id da tarefa difere do id do quadro; utilize mover_para()."
            )

        self._tarefas.append(tarefa)
        tarefa._quadro = self

    def remover_tarefa(self, tarefa: Tarefa) -> None:
        """Remove uma tarefa e desfaz sua associação com o quadro."""

        if not any(item is tarefa for item in self._tarefas):
            raise ValueError("A tarefa não pertence a este quadro.")

        if tarefa._quadro is not self:
            raise ValueError("A tarefa não possui associação válida com este quadro.")

        self._tarefas.remove(tarefa)
        tarefa._quadro = None

    def reordenar(self, nova_ordem: int) -> None:
        """Atualiza a posição do quadro na agenda."""

        self.ordem = nova_ordem
