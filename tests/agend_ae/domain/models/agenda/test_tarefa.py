import time
from datetime import UTC, datetime, timedelta, timezone

import pytest

from agend_ae.domain.models.agenda.prioridade import Prioridade
from agend_ae.domain.models.agenda.quadro import Quadro
from agend_ae.domain.models.agenda.tarefa import Tarefa


def _quadro(quadro_id: int | None = 1, ordem: int = 1) -> Quadro:
    """Cria um quadro de teste; `quadro_id=None` simula um quadro ainda não salvo."""
    return Quadro(
        id=quadro_id,
        agenda_id=1,
        ordem=ordem,
        titulo="Quadro",
        cor="#FFFFFF",
    )


def _tarefa(
    quadro_id: int = 1,
    ordem: int = 1,
    limite: datetime | None = None,
) -> Tarefa:
    """Cria uma tarefa de teste; sem `limite`, o prazo é daqui a um dia."""
    return Tarefa(
        quadro_id=quadro_id,
        ordem=ordem,
        titulo="Tarefa",
        cor="#FFFFFF",
        prioridade=Prioridade.ALTA,
        data_limite=(
            limite if limite is not None else datetime.now(UTC) + timedelta(days=1)
        ),
    )


class _QuadroQueRecusa(Quadro):
    """Quadro de teste que recusa qualquer tarefa recebida."""

    def adicionar_tarefa(self, tarefa: Tarefa) -> None:
        """Recusa a tarefa, como faria um quadro que não pode recebê-la."""
        raise ValueError("tarefa recusada pelo destino")


def _utc_ingenua(**delta: float) -> datetime:
    """Retorna agora (UTC) somado ao intervalo dado, sem fuso, como as datas lidas do banco."""
    return datetime.now(UTC).replace(tzinfo=None) + timedelta(**delta)


def test_atributos_basicos() -> None:
    """Valores iniciais: prioridade informada e tarefa não concluída."""
    tarefa = _tarefa()
    assert tarefa.prioridade is Prioridade.ALTA
    assert not tarefa.concluida


def test_concluir_e_reabrir() -> None:
    """`concluir` e `reabrir` alternam o estado de conclusão."""
    tarefa = _tarefa()
    tarefa.concluir()
    assert tarefa.concluida
    tarefa.reabrir()
    assert not tarefa.concluida


def test_ordem_invalida_falha() -> None:
    """Ordem menor que 1 é recusada e a ordem anterior é mantida."""
    tarefa = _tarefa()
    with pytest.raises(ValueError, match="maior ou igual a 1"):
        tarefa.ordem = 0
    assert tarefa.ordem == 1


def test_mover_para_transfere_associacao() -> None:
    """Ao mover, a tarefa sai da origem, entra no destino e atualiza o `quadro_id`."""
    origem, destino, tarefa = _quadro(1), _quadro(2), _tarefa(quadro_id=1)
    origem.adicionar_tarefa(tarefa)
    tarefa.mover_para(destino)
    assert origem.listar_tarefas() == []
    assert destino.listar_tarefas() == [tarefa]
    assert tarefa.quadro_id == 2


def test_mover_para_o_mesmo_quadro_falha() -> None:
    """Mover para o quadro em que já está gera erro e não altera a associação."""
    quadro, tarefa = _quadro(), _tarefa()
    quadro.adicionar_tarefa(tarefa)
    with pytest.raises(ValueError, match="já pertence a este quadro"):
        tarefa.mover_para(quadro)
    assert quadro.listar_tarefas() == [tarefa]


def test_mover_para_destino_sem_id_nao_altera_origem() -> None:
    """Destino sem id é recusado, e a tarefa permanece na origem."""
    origem, tarefa = _quadro(1), _tarefa()
    origem.adicionar_tarefa(tarefa)
    with pytest.raises(ValueError, match="precisa ter id"):
        tarefa.mover_para(_quadro(quadro_id=None))
    assert origem.listar_tarefas() == [tarefa]
    assert tarefa.quadro_id == 1


def test_mover_de_volta_ao_quadro_anterior_apos_remover() -> None:
    """Uma tarefa removida pode ser movida de volta ao quadro de onde saiu."""
    quadro, tarefa = _quadro(1), _tarefa(quadro_id=1)
    quadro.adicionar_tarefa(tarefa)
    quadro.remover_tarefa(tarefa)
    tarefa.mover_para(quadro)
    assert quadro.listar_tarefas() == [tarefa]


def test_mover_tarefa_removida_para_outro_quadro() -> None:
    """Uma tarefa removida pode ser movida para um quadro diferente."""
    origem, destino, tarefa = _quadro(1), _quadro(2), _tarefa(quadro_id=1)
    origem.adicionar_tarefa(tarefa)
    origem.remover_tarefa(tarefa)
    tarefa.mover_para(destino)
    assert destino.listar_tarefas() == [tarefa]
    assert tarefa.quadro_id == 2


def test_mover_tarefa_nunca_associada() -> None:
    """Uma tarefa criada fora de qualquer lista também pode ser movida."""
    destino, tarefa = _quadro(2), _tarefa(quadro_id=1)
    tarefa.mover_para(destino)
    assert destino.listar_tarefas() == [tarefa]
    assert tarefa.quadro_id == 2


def test_mover_restaura_origem_quando_destino_recusa() -> None:
    """Se o destino recusar a tarefa, ela volta à origem com o `quadro_id` original."""
    origem, tarefa = _quadro(1), _tarefa(quadro_id=1)
    destino = _QuadroQueRecusa(
        id=2,
        agenda_id=1,
        ordem=2,
        titulo="Destino",
        cor="#FFFFFF",
    )
    origem.adicionar_tarefa(tarefa)
    with pytest.raises(ValueError, match="tarefa recusada pelo destino"):
        tarefa.mover_para(destino)
    assert origem.listar_tarefas() == [tarefa]
    assert destino.listar_tarefas() == []
    assert tarefa.quadro_id == 1


def test_tarefa_continua_consistente_apos_mover_recusado() -> None:
    """Após um movimento recusado, a tarefa ainda pode ser movida normalmente."""
    origem, outro, tarefa = _quadro(1), _quadro(3), _tarefa(quadro_id=1)
    destino = _QuadroQueRecusa(
        id=2,
        agenda_id=1,
        ordem=2,
        titulo="Destino",
        cor="#FFFFFF",
    )
    origem.adicionar_tarefa(tarefa)
    with pytest.raises(ValueError, match="tarefa recusada pelo destino"):
        tarefa.mover_para(destino)
    tarefa.mover_para(outro)
    assert origem.listar_tarefas() == []
    assert outro.listar_tarefas() == [tarefa]
    assert tarefa.quadro_id == 3


def test_quadro_id_nao_muda_enquanto_associada() -> None:
    """Com a tarefa associada, o `quadro_id` só pode mudar por `mover_para`."""
    quadro, tarefa = _quadro(1), _tarefa(quadro_id=1)
    quadro.adicionar_tarefa(tarefa)
    with pytest.raises(ValueError, match="mover_para"):
        tarefa.quadro_id = 500
    assert tarefa.quadro_id == 1


def test_quadro_id_pode_ser_definido_sem_associacao() -> None:
    """Sem associação, o `quadro_id` pode ser atribuído livremente."""
    tarefa = _tarefa(quadro_id=1)
    tarefa.quadro_id = 5
    assert tarefa.quadro_id == 5


def test_nao_vencida_com_prazo_futuro() -> None:
    """Prazo no futuro: a tarefa não está vencida."""
    assert not _tarefa(limite=_utc_ingenua(hours=1)).esta_vencida()


def test_vencida_com_prazo_passado() -> None:
    """Prazo no passado e tarefa pendente: a tarefa está vencida."""
    assert _tarefa(limite=_utc_ingenua(hours=-1)).esta_vencida()


def test_concluida_nunca_esta_vencida() -> None:
    """Tarefa concluída não é considerada vencida, mesmo com prazo passado."""
    tarefa = _tarefa(limite=_utc_ingenua(days=-1))
    tarefa.concluir()
    assert not tarefa.esta_vencida()


def test_reaberta_volta_a_vencer() -> None:
    """Ao reabrir uma tarefa com prazo passado, ela volta a ser considerada vencida."""
    tarefa = _tarefa(limite=_utc_ingenua(days=-1))
    tarefa.concluir()
    tarefa.reabrir()
    assert tarefa.esta_vencida()


def test_vencimento_com_data_com_fuso() -> None:
    """Datas com fuso (aqui UTC-3) são comparadas corretamente com o instante atual."""
    fortaleza = timezone(timedelta(hours=-3))
    futuro = (datetime.now(UTC) + timedelta(hours=1)).astimezone(fortaleza)
    passado = (datetime.now(UTC) - timedelta(hours=1)).astimezone(fortaleza)
    assert not _tarefa(limite=futuro).esta_vencida()
    assert _tarefa(limite=passado).esta_vencida()


class _QuadroQueFalhaAposAdicionar(Quadro):
    """Simula uma falha depois de modificar parcialmente a associação."""

    def adicionar_tarefa(self, tarefa: Tarefa) -> None:
        super().adicionar_tarefa(tarefa)
        raise RuntimeError("falha após adicionar")


def test_mover_para_restaura_origem_apos_falha_parcial() -> None:
    """Uma inclusão parcial no destino deve ser desfeita."""
    origem = _quadro(1)
    destino = _QuadroQueFalhaAposAdicionar(
        id=2,
        agenda_id=1,
        ordem=2,
        titulo="Destino",
        cor="#FFFFFF",
    )
    tarefa = _tarefa(quadro_id=1)

    origem.adicionar_tarefa(tarefa)

    with pytest.raises(RuntimeError, match="falha após adicionar"):
        tarefa.mover_para(destino)

    assert origem.listar_tarefas() == [tarefa]
    assert destino.listar_tarefas() == []
    assert tarefa.quadro_id == 1
    assert tarefa._quadro is origem


def test_mover_tarefa_sem_origem_restaura_quadro_id_apos_falha() -> None:
    """Uma tarefa sem associação preserva o quadro_id original."""
    destino = _QuadroQueRecusa(
        id=2,
        agenda_id=1,
        ordem=2,
        titulo="Destino",
        cor="#FFFFFF",
    )
    tarefa = _tarefa(quadro_id=1)

    with pytest.raises(ValueError, match="tarefa recusada"):
        tarefa.mover_para(destino)

    assert tarefa.quadro_id == 1
    assert tarefa._quadro is None
    assert destino.listar_tarefas() == []


@pytest.mark.parametrize("ordem", [True, 1.5, "2"])
def test_ordem_com_tipo_invalido_falha(ordem: object) -> None:
    """A ordem aceita exclusivamente inteiros, exceto booleanos."""
    with pytest.raises(TypeError, match="número inteiro"):
        _tarefa(ordem=ordem)  # type: ignore[arg-type]


@pytest.mark.parametrize("quadro_id", [0, -1])
def test_quadro_id_invalido_falha(quadro_id: int) -> None:
    """O identificador do quadro deve ser positivo."""
    with pytest.raises(ValueError, match="maior ou igual a 1"):
        _tarefa(quadro_id=quadro_id)


def test_prioridade_invalida_falha() -> None:
    """A prioridade deve pertencer ao tipo Prioridade."""
    with pytest.raises(TypeError, match="instância de Prioridade"):
        Tarefa(
            quadro_id=1,
            ordem=1,
            titulo="Tarefa",
            cor="#FFFFFF",
            prioridade="ALTA",  # type: ignore[arg-type]
            data_limite=datetime.now(UTC),
        )


def test_data_limite_invalida_falha() -> None:
    """O prazo deve ser informado como datetime."""
    with pytest.raises(TypeError, match="data_limite"):
        Tarefa(
            quadro_id=1,
            ordem=1,
            titulo="Tarefa",
            cor="#FFFFFF",
            prioridade=Prioridade.ALTA,
            data_limite="2026-12-31", #type: ignore[arg-type]
        )


def test_id_pode_ser_definido_uma_vez() -> None:
    """Uma tarefa sem ID pode receber um identificador persistido."""
    tarefa = _tarefa()

    tarefa.id = 10

    assert tarefa.id == 10


def test_id_de_tarefa_persistida_e_imutavel() -> None:
    """Uma tarefa persistida não pode ter seu identificador alterado."""
    tarefa = _tarefa()
    tarefa.id = 1

    with pytest.raises(ValueError, match="imutável"):
        tarefa.id = 2

    assert tarefa.id == 1


def test_id_de_tarefa_persistida_nao_pode_voltar_a_none() -> None:
    """Um identificador persistido não pode ser removido."""
    tarefa = _tarefa()
    tarefa.id = 1

    with pytest.raises(ValueError, match="imutável"):
        tarefa.id = None

    assert tarefa.id == 1


@pytest.mark.skipif(not hasattr(time, "tzset"), reason="tzset indisponível")
@pytest.mark.parametrize("tz", ["Etc/GMT+3", "Etc/GMT-9", "UTC"])
def test_vencimento_independe_do_fuso_do_servidor(
    monkeypatch: pytest.MonkeyPatch, tz: str
) -> None:
    """O resultado não depende do fuso do servidor, pois datas sem fuso são tratadas como UTC."""
    monkeypatch.setenv("TZ", tz)
    time.tzset()
    try:
        assert not _tarefa(limite=_utc_ingenua(hours=1)).esta_vencida()
        assert _tarefa(limite=_utc_ingenua(hours=-1)).esta_vencida()
    finally:
        monkeypatch.undo()
        time.tzset()
