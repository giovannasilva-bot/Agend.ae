from datetime import UTC, datetime

from ...mixins import TimestampMixin
from .banner import Banner
from .excecoes import (
    AgendaArquivadaError,
    TransicaoStatusInvalidaError,
    UltimoQuadroError,
)
from .observador_agenda import ObservadorAgenda
from .quadro import Quadro
from .status_agenda import StatusAgenda
from .tarefa import Tarefa


class Agenda(Banner, TimestampMixin):
    """Classe que modela as agendas usadas para organizar a rotina de um cliente."""

    def __init__(
        self,
        *,
        titulo: str,
        descricao: str | None = None,
        cor: str,
        imagem_capa: str | None = None,
        id: int | None = None,
        limite_acumulo_alerta: int,
        status: StatusAgenda = StatusAgenda.ATIVA,
        data_criacao: datetime | None = None,
        data_atualizacao: datetime | None = None,
        quadros: list[Quadro] | None = None,
    ) -> None:
        Banner.__init__(
            self, titulo=titulo, descricao=descricao, cor=cor, imagem_capa=imagem_capa
        )
        TimestampMixin.__init__(
            self,
            data_criacao=data_criacao or datetime.now(UTC),
            data_atualizacao=data_atualizacao,
        )

        if id is None:
            self._id = None
        else:
            self._id = self._validar_id_limite("id", id)

        # Não usa o setter para a agenda não nascer como já alterada
        self._limite_acumulo_alerta = self._validar_id_limite(
            "limite_acumulo_alerta", limite_acumulo_alerta
        )
        self._status = self._validar_status(status)
        self._quadros: list[Quadro] = []

        for quadro in quadros or []:
            self._validar_quadro(quadro)
            self._quadros.append(quadro)

        self._observadores: list[ObservadorAgenda] = []

    @property
    def limite_acumulo_alerta(self) -> int:
        return self._limite_acumulo_alerta

    @limite_acumulo_alerta.setter
    def limite_acumulo_alerta(self, novo_limite: int) -> None:
        self._limite_acumulo_alerta = self._validar_id_limite(
            "limite_acumulo_alerta", novo_limite
        )

        self._registrar_atualizacao()

    @property
    def id(self) -> int | None:
        return self._id

    @id.setter
    def id(self, novo_id: int) -> None:
        if self._id is not None:
            raise ValueError("O id de uma agenda salva não pode ser alterado")

        self._id = self._validar_id_limite("id", novo_id)

    @property
    def status(self) -> StatusAgenda:
        return self._status

    @staticmethod
    def _validar_id_limite(nome_do_campo: str, valor: int) -> int:
        """Função para validar se o valor é um inteiro maior que zero"""
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError(
                f"O {nome_do_campo} deve ser um número inteiro, não {type(valor).__name__}"
            )

        if valor < 1:
            raise ValueError(f"O {nome_do_campo} deve ser maior que zero")

        return valor

    @staticmethod
    def _validar_status(status: StatusAgenda) -> StatusAgenda:
        """Função para validar se o status é um StatusAgenda"""
        if not isinstance(status, StatusAgenda):
            raise TypeError(
                f"O status deve ser um StatusAgenda, não {type(status).__name__}"
            )

        return status

    def atualizar_banner(
        self, *, titulo: str, descricao: str | None, cor: str, imagem_capa: str | None
    ) -> None:
        """Função para substituir os atributos visuais e registrar a atualização"""
        super().atualizar_banner(
            titulo=titulo, descricao=descricao, cor=cor, imagem_capa=imagem_capa
        )

        self._registrar_atualizacao()

    def arquivar(self) -> None:
        """Função para arquivar uma agenda ativa"""
        if self.status is StatusAgenda.ARQUIVADA:
            raise TransicaoStatusInvalidaError("A agenda já está arquivada")

        self._status = StatusAgenda.ARQUIVADA
        self._registrar_atualizacao()

    def reativar(self) -> None:
        """Função para reativar uma agenda arquivada"""
        if self.status is StatusAgenda.ATIVA:
            raise TransicaoStatusInvalidaError("A agenda já está ativa")

        self._status = StatusAgenda.ATIVA
        self._registrar_atualizacao()

    def listar_quadros(self) -> list[Quadro]:
        """Função para listar os quadros em ordem de posição"""
        return sorted(self._quadros, key=lambda quadro: quadro.ordem)

    def adicionar_quadro(self, quadro: Quadro) -> None:
        """Função para adicionar um quadro a uma agenda ativa"""
        if self.status is StatusAgenda.ARQUIVADA:
            raise AgendaArquivadaError("Uma agenda arquivada não recebe quadros")

        self._validar_quadro(quadro)

        self._quadros.append(quadro)

        self._registrar_atualizacao()

    def _buscar_quadro(self, quadro_id: int) -> Quadro:
        """Função para buscar um quadro da agenda pelo id"""
        for quadro in self._quadros:
            if quadro.id == quadro_id:
                return quadro

        raise ValueError(f"A agenda não tem o quadro {quadro_id}")

    def remover_quadro(self, quadro_id: int) -> None:
        """Função para remover um quadro de uma agenda ativa"""
        if self.status is StatusAgenda.ARQUIVADA:
            raise AgendaArquivadaError("Uma agenda arquivada não perde quadros")

        quadro = self._buscar_quadro(quadro_id)

        if len(self._quadros) == 1:
            raise UltimoQuadroError("A agenda precisa ter ao menos um quadro")

        self._quadros.remove(quadro)

        self._registrar_atualizacao()

    def _validar_quadro(self, quadro: Quadro) -> None:
        """Função para validar se o quadro pode fazer parte da agenda"""
        if not isinstance(quadro, Quadro):
            raise TypeError(f"O quadro deve ser um Quadro, não {type(quadro).__name__}")

        if self.id is None:
            raise ValueError("A agenda precisa ter id para receber quadros")

        if quadro.agenda_id != self.id:
            raise ValueError("O quadro pertence a outra agenda")

        if quadro in self._quadros:
            raise ValueError("O quadro já está na agenda")

        if any(item.ordem == quadro.ordem for item in self._quadros):
            raise ValueError(f"A agenda já tem um quadro na posição {quadro.ordem}")

    def _listar_tarefas(self) -> list[Tarefa]:
        """Função para reunir as tarefas de todos os quadros da agenda"""
        tarefas: list[Tarefa] = []

        for quadro in self._quadros:
            tarefas.extend(quadro.listar_tarefas())

        return tarefas

    def calcular_progresso(self) -> float:
        """Função para calcular a porcentagem de tarefas concluídas da agenda"""
        tarefas = self._listar_tarefas()

        if not tarefas:
            return 0

        concluidas = sum(1 for item in tarefas if item.concluida)

        progresso = (concluidas / len(tarefas)) * 100

        return progresso
