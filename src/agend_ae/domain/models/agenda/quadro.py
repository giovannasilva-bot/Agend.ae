from dataclasses import dataclass, field
from datetime import UTC, datetime

from .banner import Banner
from .tarefa import Tarefa


@dataclass(kw_only=True, eq=False, init=False)
class Quadro(Banner):
    """Classe abstrata que representa uma coluna responsável por organizar tarefas."""

    id: int | None = field(default=None)
    agenda_id: int
    ordem: int
    data_criacao: datetime
    data_atualizacao: datetime | None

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
        data_criacao: datetime | None = None,
        data_atualizacao: datetime | None = None,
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
        self.data_criacao = (
            data_criacao
            if data_criacao is not None
            else datetime.now(UTC)
        )
        self.data_atualizacao = data_atualizacao
        self._tarefas = []

    def __setattr__(self, nome: str, valor: object) -> None:
        """Valida atributos que possuem restrições de domínio."""

        if nome in {"id", "agenda_id", "ordem"}:
            if nome == "id" and valor is None:
                super().__setattr__(nome, valor)
                return

            if isinstance(valor, bool) or not isinstance(valor, int):
                raise TypeError(
                    f"{nome} deve ser um número inteiro."
                )

            if valor < 1:
                raise ValueError(
                    f"{nome} deve ser maior ou igual a 1."
                )

        if nome == "data_criacao" and not isinstance(valor, datetime):
            raise TypeError("data_criacao deve ser um datetime.")

        if (
            nome == "data_atualizacao"
            and valor is not None
            and not isinstance(valor, datetime)
        ):
            raise TypeError(
                "data_atualizacao deve ser um datetime ou None."
            )

        super().__setattr__(nome, valor)

    def listar_tarefas(self) -> list[Tarefa]:
        """Retorna uma cópia das tarefas, ordenadas por posição."""
        return sorted(
            self._tarefas,
            key=lambda tarefa: tarefa.ordem,
        )

    def adicionar_tarefa(self, tarefa: Tarefa) -> None:
        """Associa uma tarefa ao quadro.

        Raises:
            TypeError: se o objeto informado não for uma Tarefa.
            ValueError: se a associação violar as regras do domínio.
        """
        if not isinstance(tarefa, Tarefa):
            raise TypeError("O objeto informado deve ser uma Tarefa.")

        if self.id is None:
            raise ValueError(
                "O quadro precisa ter id para receber tarefas."
            )

        if tarefa in self._tarefas:
            raise ValueError(
                "A tarefa já pertence a este quadro."
            )

        if tarefa._quadro is not None:
            raise ValueError(
                "A tarefa já pertence a outro quadro."
            )

        if tarefa.quadro_id != self.id:
            raise ValueError(
                "O quadro_id da tarefa difere do id do quadro; "
                "utilize mover_para()."
            )

        self._tarefas.append(tarefa)
        tarefa._quadro = self

    def remover_tarefa(self, tarefa: Tarefa) -> None:
        """Desvincula uma tarefa deste quadro.

        Raises:
            ValueError: se a associação não estiver consistente.
        """
        if tarefa not in self._tarefas or tarefa._quadro is not self:
            raise ValueError(
                "A tarefa não possui associação válida com este quadro."
            )

        self._tarefas.remove(tarefa)
        tarefa._quadro = None

    def _reverter_adicao(self, tarefa: Tarefa) -> None:
        """Desfaz uma inclusão parcial durante uma transferência."""

        if tarefa in self._tarefas:
            self._tarefas.remove(tarefa)

        if tarefa._quadro is self:
            tarefa._quadro = None

    def _restaurar_associacao(self, tarefa: Tarefa) -> None:
        """Restaura a associação anterior após uma transferência malsucedida.

        Este método é interno e utilizado pela operação de movimentação.
        """
        if self.id is None or tarefa.quadro_id != self.id:
            raise RuntimeError(
                "Não foi possível restaurar a associação da tarefa."
            )

        if tarefa._quadro not in (None, self):
            raise RuntimeError(
                "A tarefa já está associada a outro quadro."
            )

        if tarefa not in self._tarefas:
            self._tarefas.append(tarefa)

        tarefa._quadro = self

    def reordenar(self, nova_ordem: int) -> None:
        """Atualiza a posição do quadro na agenda."""
        self.ordem = nova_ordem
