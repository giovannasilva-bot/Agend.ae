from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from .banner import Banner
from .prioridade import Prioridade

if TYPE_CHECKING:
    from .quadro import Quadro


@dataclass(kw_only=True, eq=False, init=False)
class Tarefa(Banner):
    """Representa uma atividade que deve ser realizada.

    A tarefa pertence a um Quadro e possui prazo, prioridade e estado
    de conclusão.
    """

    # Atributos herdados de Banner.
    titulo: str = field()
    descricao: str | None = field()
    cor: str = field()
    imagem_capa: str | None = field()

    # Atributos próprios.
    id: int | None = field(default=None)
    quadro_id: int
    ordem: int
    prioridade: Prioridade
    data_limite: datetime
    concluida: bool = field(default=False)
    data_criacao: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )
    data_atualizacao: datetime | None = field(default=None)

    # Associação interna com Quadro.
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
        self.quadro_id = quadro_id
        self.ordem = ordem
        self.prioridade = prioridade
        self.data_limite = data_limite
        self.concluida = concluida

        self.data_criacao = (
            data_criacao
            if data_criacao is not None
            else datetime.now(UTC)
        )

        self.data_atualizacao = data_atualizacao
        self._quadro = None

    def __setattr__(self, nome: str, valor: object) -> None:
        """Valida atributos que possuem restrições de domínio."""

        if nome in {"id", "quadro_id", "ordem"}:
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

        if nome == "prioridade" and not isinstance(valor, Prioridade):
            raise TypeError(
                "prioridade deve ser uma instância de Prioridade."
            )

        if nome == "data_limite" and not isinstance(valor, datetime):
            raise TypeError("data_limite deve ser um datetime.")

        if nome == "concluida" and not isinstance(valor, bool):
            raise TypeError("concluida deve ser um booleano.")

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

        if (
            nome == "quadro_id"
            and getattr(self, "_quadro", None) is not None
            and valor != self.quadro_id
        ):
            raise ValueError(
                "Utilize mover_para() para transferir a tarefa."
            )

        super().__setattr__(nome, valor)

    def concluir(self) -> None:
        """Marca a tarefa como concluída."""
        self.concluida = True

    def reabrir(self) -> None:
        """Reabre uma tarefa anteriormente concluída."""
        self.concluida = False

    def mover_para(self, quadro: Quadro) -> None:
        """Transfere a tarefa para outro quadro.

        Se a operação falhar, tenta restaurar a associação anterior
        e o quadro_id original.

        Args:
            quadro: quadro que receberá a tarefa.

        Raises:
            ValueError: se o destino não possuir id ou se a tarefa
                já pertencer ao destino.
        """
        if quadro.id is None:
            raise ValueError(
                "O quadro de destino precisa ter id."
            )

        origem = self._quadro

        if origem is quadro or (
            origem is not None and quadro.id == self.quadro_id
        ):
            raise ValueError(
                "A tarefa já pertence a este quadro."
            )

        quadro_id_anterior = self.quadro_id

        try:
            if origem is not None:
                origem.remover_tarefa(self)

            self.quadro_id = quadro.id
            quadro.adicionar_tarefa(self)

        except Exception:
            try:
                quadro._reverter_adicao(self)

                self.quadro_id = quadro_id_anterior

                if origem is not None:
                    origem._restaurar_associacao(self)

            except Exception as erro_restauracao:
                raise RuntimeError(
                    "A transferência falhou e não foi possível "
                    "restaurar integralmente a associação original."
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
