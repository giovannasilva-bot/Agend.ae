from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from .banner import Banner
from .prioridade import Prioridade

if TYPE_CHECKING:
    from .quadro import Quadro


class TimestampMixin:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    data_criacao: datetime
    data_atualizacao: datetime | None = field(default=None)


_ATRIBUTO_AUSENTE = object()


@dataclass(kw_only=True, eq=False, init=False)
class Tarefa(Banner, TimestampMixin):
    """Representa uma atividade que deve ser realizada.

    A tarefa pertence a um Quadro e possui prazo, prioridade e estado
    de conclusão.
    """

    id: int | None = field(default=None)
    quadro_id: int
    ordem: int
    prioridade: Prioridade
    data_limite: datetime
    concluida: bool = field(default=False)

    _quadro: Quadro | None = field(
        default=None,
        init=False,
        repr=False,
    )

    def __init__(
        self,
        *,
        id: int | None = None,
        quadro_id: int,
        ordem: int,
        titulo: str,
        descricao: str | None = None,
        cor: str,
        imagem_capa: str | None = None,
        prioridade: Prioridade,
        data_limite: datetime,
        concluida: bool = False,
    ) -> None:
        super().__init__(
            titulo=titulo,
            descricao=descricao,
            cor=cor,
            imagem_capa=imagem_capa,
        )

        self.id = id
        self.quadro_id = quadro_id
        self.ordem = ordem
        self.prioridade = prioridade
        self.data_limite = data_limite
        self.concluida = concluida
        self._quadro = None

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
                raise ValueError("O id de uma tarefa persistida é imutável.")

        elif nome in {"quadro_id", "ordem"}:
            if isinstance(valor, bool) or not isinstance(valor, int):
                raise TypeError(f"{nome} deve ser um número inteiro.")

            if valor < 1:
                raise ValueError(f"{nome} deve ser maior ou igual a 1.")

        elif nome == "prioridade":
            if not isinstance(valor, Prioridade):
                raise TypeError("prioridade deve ser uma instância de Prioridade.")

        elif nome == "data_limite":
            if not isinstance(valor, datetime):
                raise TypeError("data_limite deve ser um datetime.")

        elif nome == "concluida" and not isinstance(valor, bool):
            raise TypeError("concluida deve ser um booleano.")

        if (
            nome == "quadro_id"
            and getattr(self, "_quadro", None) is not None
            and valor != self.quadro_id
        ):
            raise ValueError("Utilize mover_para() para transferir a tarefa.")

        super().__setattr__(nome, valor)

    @property
    def quadro(self) -> Quadro | None:
        """Retorna o quadro associado à tarefa."""

        return self._quadro

    def concluir(self) -> None:
        """Marca a tarefa como concluída."""

        self.concluida = True

    def reabrir(self) -> None:
        """Reabre uma tarefa anteriormente concluída."""

        self.concluida = False

    def mover_para(self, quadro: Quadro) -> None:
        """Transfere a tarefa para outro quadro.

        Se a operação falhar, restaura o estado anterior das associações
        e dos identificadores.
        """

        from .quadro import Quadro

        if not isinstance(quadro, Quadro):
            raise TypeError("O destino deve ser uma instância de Quadro.")

        if quadro.id is None:
            raise ValueError("O quadro de destino precisa ter id.")

        origem = self._quadro

        if origem is quadro:
            raise ValueError("A tarefa já pertence a este quadro.")

        if origem is not None and quadro.id == self.quadro_id:
            raise ValueError("A tarefa já pertence a este quadro.")

        if any(item is self for item in quadro._tarefas):
            raise RuntimeError(
                "O destino já contém a tarefa, mas a associação está inconsistente."
            )

        if origem is not None:
            if origem.id != self.quadro_id:
                raise RuntimeError(
                    "O quadro_id da tarefa não corresponde ao quadro de origem."
                )

            if not any(item is self for item in origem._tarefas):
                raise RuntimeError("O quadro de origem não contém a tarefa associada.")

        # Snapshot do estado anterior à transferência.
        quadro_id_anterior = self.quadro_id
        quadro_anterior = self._quadro

        tarefas_origem_anteriores: list[Tarefa] = (
            origem._tarefas.copy() if origem is not None else []
        )
        tarefas_destino_anteriores = quadro._tarefas.copy()

        try:
            if origem is not None:
                origem.remover_tarefa(self)

            self.quadro_id = quadro.id
            quadro.adicionar_tarefa(self)

        except Exception:
            try:
                # Restaura as coleções exatamente como estavam.
                if origem is not None:
                    origem._tarefas[:] = tarefas_origem_anteriores

                quadro._tarefas[:] = tarefas_destino_anteriores

                # Restaura os atributos da tarefa.
                object.__setattr__(
                    self,
                    "quadro_id",
                    quadro_id_anterior,
                )
                object.__setattr__(
                    self,
                    "_quadro",
                    quadro_anterior,
                )

            except Exception as erro_restauracao:
                raise RuntimeError(
                    "A transferência falhou e não foi possível "
                    "restaurar integralmente o estado original."
                ) from erro_restauracao

            raise

    def esta_vencida(self) -> bool:
        """Verifica se o prazo expirou e a tarefa não foi concluída.

        Datas sem offset de fuso horário são interpretadas como UTC.
        """

        if self.concluida:
            return False

        limite = self.data_limite

        if limite.utcoffset() is None:
            limite = limite.replace(tzinfo=UTC)

        return limite < datetime.now(UTC)
