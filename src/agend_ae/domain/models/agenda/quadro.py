from dataclasses import dataclass, field
from datetime import datetime

from agend_ae.domain.mixins.timestamp_mixin import TimestampMixin

from .banner import Banner
from .tarefa import Tarefa


class _AtributoAusente:
    """Representa um argumento que não foi informado."""


_ATRIBUTO_AUSENTE = _AtributoAusente()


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
        data_criacao: datetime | _AtributoAusente = _ATRIBUTO_AUSENTE,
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
        self._tarefas = []

        # Inicializa e valida os timestamps.
        if isinstance(data_criacao, _AtributoAusente):
            TimestampMixin.__init__(
                self,
                data_atualizacao=data_atualizacao,
            )
        else:
            TimestampMixin.__init__(
                self,
                data_criacao=data_criacao,
                data_atualizacao=data_atualizacao,
            )

        TimestampMixin.__post_init__(self)

    def __setattr__(self, nome: str, valor: object) -> None:
        """Valida atributos e registra alterações relevantes."""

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

        atributos_monitorados = {
            "titulo",
            "descricao",
            "cor",
            "imagem_capa",
            "agenda_id",
            "ordem",
        }

        valor_anterior = getattr(self, nome, None)

        super().__setattr__(nome, valor)

        if (
            nome in atributos_monitorados
            and valor_anterior != valor
            and hasattr(self, "data_criacao")
        ):
            self._registrar_atualizacao()

    def listar_tarefas(self) -> list[Tarefa]:
        """Retorna as tarefas ordenadas por posição."""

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

        self._registrar_atualizacao()
        tarefa._registrar_atualizacao()

    def remover_tarefa(self, tarefa: Tarefa) -> None:
        """Remove uma tarefa e desfaz sua associação com o quadro."""

        if not any(item is tarefa for item in self._tarefas):
            raise ValueError("A tarefa não pertence a este quadro.")

        if tarefa._quadro is not self:
            raise ValueError("A tarefa não possui associação válida com este quadro.")

        self._tarefas.remove(tarefa)
        tarefa._quadro = None

        self._registrar_atualizacao()
        tarefa._registrar_atualizacao()

    def reordenar(self, nova_ordem: int) -> None:
        """Atualiza a posição do quadro na agenda."""

        self.ordem = nova_ordem