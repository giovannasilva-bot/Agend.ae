from dataclasses import FrozenInstanceError
from datetime import UTC, datetime

import pytest

from agend_ae.domain.models.log.h_admin import HAdmin
from agend_ae.domain.models.log.h_cliente import HCliente
from agend_ae.domain.models.log.log import Log
from agend_ae.domain.models.log.log_admin import LogAdmin
from agend_ae.domain.models.log.log_cliente import LogCliente
from agend_ae.domain.models.log.tipo_acao import TipoAcao


def test_tipo_acao_agenda_criar():
    """Verifica se a ação AGENDA_CRIAR possui o valor esperado."""
    assert TipoAcao.AGENDA_CRIAR.value == "AGENDA_CRIAR"


def test_tipo_acao_possui_valores_esperados():
    """Verifica se os tipos de ação estão definidos corretamente."""
    assert TipoAcao.AGENDA_CRIAR.value == "AGENDA_CRIAR"
    assert TipoAcao.QUADRO_CRIAR.value == "QUADRO_CRIAR"
    assert TipoAcao.TAREFA_CRIAR.value == "TAREFA_CRIAR"
    assert TipoAcao.TAREFA_ATUALIZAR.value == "TAREFA_ATUALIZAR"
    assert TipoAcao.ADMIN_CRIAR.value == "ADMIN_CRIAR"
    assert TipoAcao.CLIENTE_INATIVAR.value == "CLIENTE_INATIVAR"
    assert TipoAcao.ADMIN_SUSPENDER.value == "ADMIN_SUSPENDER"
    assert TipoAcao.HISTORICO_CONSULTAR.value == "HISTORICO_CONSULTAR"


def test_log_cliente_e_log_admin_herdam_de_log():
    """Verifica a herança dos models de log."""
    assert issubclass(LogCliente, Log)
    assert issubclass(LogAdmin, Log)


def test_log_cliente_criacao():
    """Verifica a criação de um registro de log de cliente."""
    log = LogCliente(
        id=1,
        data_hora=datetime.now(UTC),
        acao=TipoAcao.AGENDA_CRIAR,
        descricao="Criação de agenda",
        ip_origem="127.0.0.1",
        status_sucesso=True,
        severidade="INFO",
        entidade_afetada="Agenda",
        entidade_id=10,
    )

    assert log.id == 1
    assert log.acao == TipoAcao.AGENDA_CRIAR
    assert log.entidade_afetada == "Agenda"
    assert log.entidade_id == 10
    assert log.status_sucesso is True


def test_log_admin_criacao():
    """Verifica a criação de um registro de log de administrador."""
    log = LogAdmin(
        id=2,
        data_hora=datetime.now(UTC),
        acao=TipoAcao.ADMIN_CRIAR,
        descricao="Criação de administrador",
        ip_origem="127.0.0.1",
        status_sucesso=True,
        severidade="INFO",
        id_admin=5,
        nivel_acesso_nome="MASTER",
        permissao_chave="ADMIN_CRIAR",
        alvo_id=10,
    )

    assert log.id == 2
    assert log.acao == TipoAcao.ADMIN_CRIAR
    assert log.id_admin == 5
    assert log.nivel_acesso_nome == "MASTER"
    assert log.permissao_chave == "ADMIN_CRIAR"
    assert log.alvo_id == 10


def test_h_cliente_criacao():
    """Verifica a criação do histórico de um cliente."""
    historico = HCliente(id=1, cliente_id=10)

    assert historico.id == 1
    assert historico.cliente_id == 10


def test_h_admin_criacao():
    """Verifica a criação do histórico de um administrador."""
    historico = HAdmin(id=1, admin_id=5)

    assert historico.id == 1
    assert historico.admin_id == 5


def test_h_cliente_nao_permite_alteracao():
    """Verifica se os atributos de HCliente são imutáveis."""
    historico = HCliente(id=1, cliente_id=10)

    with pytest.raises(FrozenInstanceError):
        historico.cliente_id = 20
