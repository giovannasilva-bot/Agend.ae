"""Testes unitários dos models do domínio de aviso."""

from datetime import datetime, timedelta
from typing import Any

import pytest

from agend_ae.domain.models.aviso import (
    Admin_MensagemMonitoramento,
    Alerta,
    AlertaCumulativo,
    AlertaMonitoramento,
    AlertaNormal,
    Aviso,
    Lembrete,
    MensagemMonitoramento,
)
from agend_ae.domain.models.aviso.alerta import Prioridade
from agend_ae.domain.models.aviso.alerta_cumulativo import Agenda
from agend_ae.domain.models.aviso.alerta_monitoramento import Admin, Permissao
from agend_ae.domain.models.aviso.alerta_normal import Tarefa
from agend_ae.domain.models.aviso.mensagem_monitoramento import LogAdmin


# ---------- Fábricas ----------


def dados_timestamp() -> dict[str, Any]:
    """Campos exigidos pelo TimestampMixin provisório."""
    return {
        "data_criacao": datetime(2026, 6, 15, 10, 0),
        "data_atualizacao": None,
    }


def dados_aviso() -> dict[str, Any]:
    """Campos obrigatórios comuns a todo aviso."""
    return {
        **dados_timestamp(),
        "mensagem": "Aviso importante do sistema",
    }


def dados_alerta() -> dict[str, Any]:
    """Campos obrigatórios comuns a todo alerta."""
    return {
        **dados_aviso(),
        "prioridade": Prioridade.MEDIA,
    }


def criar_tarefa(**extras: Any) -> Tarefa:
    """Cria uma Tarefa auxiliar válida."""
    dados: dict[str, Any] = {
        "id": 10,
        "titulo": "Entregar modelagem UML",
        "data_limite": datetime(2026, 6, 15, 14, 0),
    }
    return Tarefa(**(dados | extras))


def criar_agenda(**extras: Any) -> Agenda:
    """Cria uma Agenda auxiliar válida."""
    dados: dict[str, Any] = {
        "id": 5,
        "titulo": "Faculdade",
        "limite_acumulo_alerta": 3,
    }
    return Agenda(**(dados | extras))


def criar_permissao(**extras: Any) -> Permissao:
    """Cria uma Permissao auxiliar válida."""
    dados: dict[str, Any] = {
        "id": 1,
        "nome": "usuario.excluir",
    }
    return Permissao(**(dados | extras))


def criar_admin(**extras: Any) -> Admin:
    """Cria um Admin auxiliar válida."""
    dados: dict[str, Any] = {
        "id": 2,
        "nome": "Carlos",
        "email": "carlos@email.com",
    }
    return Admin(**(dados | extras))


def criar_log_admin(**extras: Any) -> LogAdmin:
    """Cria um LogAdmin auxiliar válido."""
    dados: dict[str, Any] = {
        "id": 99,
        "acao": "Excluiu usuário id=42",
        "data_hora": datetime(2026, 6, 15, 11, 30),
    }
    return LogAdmin(**(dados | extras))


def criar_lembrete(**extras: Any) -> Lembrete:
    """Cria um Lembrete válido, permitindo sobrescrever campos."""
    dados: dict[str, Any] = {
        **dados_aviso(),
        "tarefa": criar_tarefa(),
        "antecedencia_horas": 2,
    }
    return Lembrete(**(dados | extras))


def criar_alerta_normal(**extras: Any) -> AlertaNormal:
    """Cria um AlertaNormal válido, permitindo sobrescrever campos."""
    dados: dict[str, Any] = {
        **dados_alerta(),
        "tarefa": criar_tarefa(),
    }
    return AlertaNormal(**(dados | extras))


def criar_alerta_cumulativo(**extras: Any) -> AlertaCumulativo:
    """Cria um AlertaCumulativo válido, permitindo sobrescrever campos."""
    dados: dict[str, Any] = {
        **dados_alerta(),
        "agenda": criar_agenda(),
        "total_tarefas_vencidas": 3,
    }
    return AlertaCumulativo(**(dados | extras))


def criar_alerta_monitoramento(**extras: Any) -> AlertaMonitoramento:
    """Cria um AlertaMonitoramento válido, permitindo sobrescrever campos."""
    dados: dict[str, Any] = {
        "id": 1,
        "descricao": "Monitorar exclusão de usuários",
        "permissao": criar_permissao(),
    }
    return AlertaMonitoramento(**(dados | extras))


def criar_mensagem_monitoramento(**extras: Any) -> MensagemMonitoramento:
    """Cria uma MensagemMonitoramento válida, permitindo sobrescrever campos."""
    dados: dict[str, Any] = {
        **dados_alerta(),
        "alerta_monitoramento": criar_alerta_monitoramento(),
        "log_admin": criar_log_admin(),
    }
    return MensagemMonitoramento(**(dados | extras))


def criar_admin_mensagem_monitoramento(**extras: Any) -> Admin_MensagemMonitoramento:
    """Cria uma associação Admin_MensagemMonitoramento válida."""
    dados: dict[str, Any] = {
        "admin": criar_admin(),
        "mensagem_monitoramento": criar_mensagem_monitoramento(),
    }
    return Admin_MensagemMonitoramento(**(dados | extras))


# ---------- Aviso e Alerta (Abstratas) ----------


def test_aviso_nao_pode_ser_instanciado() -> None:
    with pytest.raises(TypeError, match="abstrata"):
        Aviso(**dados_aviso())


def test_alerta_nao_pode_ser_instanciado() -> None:
    with pytest.raises(TypeError, match="abstrata"):
        Alerta(**dados_alerta())


@pytest.mark.parametrize(
    "classe",
    [Alerta, Lembrete, AlertaNormal, AlertaCumulativo, MensagemMonitoramento],
)
def test_hierarquia_herda_de_aviso(classe: type) -> None:
    assert issubclass(classe, Aviso)


@pytest.mark.parametrize(
    "classe",
    [AlertaNormal, AlertaCumulativo, MensagemMonitoramento],
)
def test_especializacoes_herdam_de_alerta(classe: type) -> None:
    assert issubclass(classe, Alerta)


@pytest.mark.parametrize(
    "fabrica",
    [
        criar_lembrete,
        criar_alerta_normal,
        criar_alerta_cumulativo,
        criar_mensagem_monitoramento,
    ],
)
def test_valores_padrao_de_aviso(fabrica: Any) -> None:
    aviso = fabrica()

    assert aviso.id is None
    assert aviso.data_atualizacao is None


@pytest.mark.parametrize(
    "fabrica",
    [criar_alerta_normal, criar_alerta_cumulativo, criar_mensagem_monitoramento],
)
def test_alerta_nasce_nao_lido_e_pode_ser_marcado_como_lido(fabrica: Any) -> None:
    alerta = fabrica()

    assert alerta.lida is False

    alerta.marcar_como_lida()

    assert alerta.lida is True


@pytest.mark.parametrize("campo", ["mensagem", "data_criacao", "prioridade"])
def test_campos_obrigatorios_de_alerta(campo: str) -> None:
    dados = {
        **dados_alerta(),
        "tarefa": criar_tarefa(),
    }
    del dados[campo]

    with pytest.raises(TypeError, match=campo):
        AlertaNormal(**dados)


# ---------- Lembrete ----------


@pytest.mark.parametrize("horas", [1, 12, 24])
def test_lembrete_aceita_antecedencia_entre_1_e_24_horas(horas: int) -> None:
    lembrete = criar_lembrete(antecedencia_horas=horas)

    assert lembrete.antecedencia_horas == horas


@pytest.mark.parametrize("horas", [0, -1, 25])
def test_lembrete_rejeita_antecedencia_fora_do_intervalo(horas: int) -> None:
    with pytest.raises(ValueError):
        criar_lembrete(antecedencia_horas=horas)


def test_lembrete_calcula_horario_envio_subtraindo_antecedencia() -> None:
    prazo = datetime(2026, 6, 15, 14, 0)
    tarefa = criar_tarefa(data_limite=prazo)
    lembrete = criar_lembrete(tarefa=tarefa, antecedencia_horas=3)

    assert lembrete.calcular_horario_envio() == prazo - timedelta(hours=3)



# ---------- AlertaNormal ----------


def test_alerta_normal_criacao() -> None:
    tarefa = criar_tarefa()
    alerta = criar_alerta_normal(tarefa=tarefa, prioridade=Prioridade.ALTA)

    assert alerta.tarefa is tarefa
    assert alerta.prioridade is Prioridade.ALTA


# ---------- AlertaCumulativo ----------


def test_alerta_cumulativo_criacao() -> None:
    agenda = criar_agenda()
    alerta = criar_alerta_cumulativo(agenda=agenda, total_tarefas_vencidas=4)

    assert alerta.agenda is agenda
    assert alerta.total_tarefas_vencidas == 4


@pytest.mark.parametrize("total", [0, -2])
def test_alerta_cumulativo_rejeita_total_nao_positivo(total: int) -> None:
    with pytest.raises(ValueError):
        criar_alerta_cumulativo(total_tarefas_vencidas=total)


# ---------- AlertaMonitoramento e MensagemMonitoramento ----------


def test_alerta_monitoramento_criacao_com_valores_padrao() -> None:
    permissao = criar_permissao()
    monitoramento = criar_alerta_monitoramento(permissao=permissao)

    assert monitoramento.permissao is permissao
    assert monitoramento.admins_inscritos == []
    assert isinstance(monitoramento.data_criacao, datetime)


def test_alerta_monitoramento_notificar_admins_pendente() -> None:
    monitoramento = criar_alerta_monitoramento()

    with pytest.raises(NotImplementedError):
        monitoramento.notificar_admins()


def test_mensagem_monitoramento_criacao() -> None:
    monitoramento = criar_alerta_monitoramento()
    log = criar_log_admin()
    mensagem = criar_mensagem_monitoramento(
        alerta_monitoramento=monitoramento,
        log_admin=log,
        prioridade=Prioridade.CRITICA,
    )

    assert mensagem.id is None
    assert mensagem.alerta_monitoramento is monitoramento
    assert mensagem.log_admin is log
    assert mensagem.prioridade is Prioridade.CRITICA


def test_admin_mensagem_monitoramento_controle_de_leitura() -> None:
    admin = criar_admin()
    mensagem = criar_mensagem_monitoramento()
    associacao = criar_admin_mensagem_monitoramento(
        admin=admin,
        mensagem_monitoramento=mensagem,
    )

    assert associacao.admin is admin
    assert associacao.mensagem_monitoramento is mensagem
    assert associacao.lida is False

    associacao.marcar_como_lida()

    assert associacao.lida is True