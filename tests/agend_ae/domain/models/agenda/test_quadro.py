from datetime import UTC, datetime, timedelta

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


def test_listar_tarefas_ordenadas_por_ordem() -> None:
    """As tarefas são listadas pela ordem, e não pela sequência de inclusão."""
    quadro = _quadro()
    segunda, primeira = _tarefa(ordem=2), _tarefa(ordem=1)
    quadro.adicionar_tarefa(segunda)
    quadro.adicionar_tarefa(primeira)
    assert quadro.listar_tarefas() == [primeira, segunda]


def test_listar_tarefas_devolve_copia() -> None:
    """Alterar a lista devolvida não altera as tarefas do quadro."""
    quadro = _quadro()
    quadro.adicionar_tarefa(_tarefa())
    quadro.listar_tarefas().clear()
    assert len(quadro.listar_tarefas()) == 1


def test_listar_tarefas_de_quadro_vazio() -> None:
    """Um quadro sem tarefas devolve lista vazia."""
    assert _quadro().listar_tarefas() == []


def test_cada_quadro_tem_a_sua_lista() -> None:
    """Tarefas de um quadro não aparecem em outro."""
    a, b = _quadro(1), _quadro(2)
    a.adicionar_tarefa(_tarefa(quadro_id=1))
    assert b.listar_tarefas() == []


def test_adicionar_tarefa_associa() -> None:
    """Uma tarefa adicionada passa a constar na listagem do quadro."""
    quadro, tarefa = _quadro(7), _tarefa(quadro_id=7)
    quadro.adicionar_tarefa(tarefa)
    assert quadro.listar_tarefas() == [tarefa]


def test_adicionar_tarefa_duplicada_falha() -> None:
    """A mesma tarefa não pode ser adicionada duas vezes ao mesmo quadro."""
    quadro, tarefa = _quadro(), _tarefa()
    quadro.adicionar_tarefa(tarefa)
    with pytest.raises(ValueError, match="já pertence a este quadro"):
        quadro.adicionar_tarefa(tarefa)


def test_adicionar_tarefa_de_outro_quadro_falha() -> None:
    """Uma tarefa já associada a outro quadro deve ser movida, não adicionada."""
    a, b, tarefa = _quadro(1), _quadro(2), _tarefa(quadro_id=1)
    a.adicionar_tarefa(tarefa)
    with pytest.raises(ValueError, match="outro quadro"):
        b.adicionar_tarefa(tarefa)
    assert b.listar_tarefas() == []


def test_adicionar_em_quadro_sem_id_falha() -> None:
    """Um quadro sem id não pode receber tarefas."""
    with pytest.raises(ValueError, match="precisa ter id"):
        _quadro(quadro_id=None).adicionar_tarefa(_tarefa())


def test_adicionar_tarefa_com_quadro_id_divergente_falha_sem_alterar() -> None:
    """Se o `quadro_id` da tarefa difere do id do quadro, a adição falha e nada é alterado."""
    quadro, tarefa = _quadro(1), _tarefa(quadro_id=99)
    with pytest.raises(ValueError, match="difere"):
        quadro.adicionar_tarefa(tarefa)
    assert tarefa.quadro_id == 99
    assert quadro.listar_tarefas() == []


def test_remover_tarefa_desvincula() -> None:
    """Após a remoção, a tarefa deixa de constar no quadro."""
    quadro, tarefa = _quadro(), _tarefa()
    quadro.adicionar_tarefa(tarefa)
    quadro.remover_tarefa(tarefa)
    assert quadro.listar_tarefas() == []


def test_tarefa_removida_pode_ser_adicionada_novamente() -> None:
    """Uma tarefa removida pode voltar ao mesmo quadro."""
    quadro, tarefa = _quadro(), _tarefa()
    quadro.adicionar_tarefa(tarefa)
    quadro.remover_tarefa(tarefa)
    quadro.adicionar_tarefa(tarefa)
    assert quadro.listar_tarefas() == [tarefa]


def test_remover_tarefa_inexistente_falha() -> None:
    """Remover uma tarefa que não pertence ao quadro gera erro, sem falha silenciosa."""
    with pytest.raises(ValueError, match="não pertence"):
        _quadro().remover_tarefa(_tarefa())


def test_reordenar_atualiza_ordem() -> None:
    """`reordenar` atualiza a posição do quadro."""
    quadro = _quadro()
    quadro.reordenar(3)
    assert quadro.ordem == 3


@pytest.mark.parametrize("ordem", [0, -7])
def test_reordenar_ordem_invalida_falha_sem_alterar(ordem: int) -> None:
    """Ordem menor que 1 é recusada e a ordem anterior é mantida."""
    quadro = _quadro(ordem=2)
    with pytest.raises(ValueError, match="maior ou igual a 1"):
        quadro.reordenar(ordem)
    assert quadro.ordem == 2


def test_ordem_invalida_na_construcao_ou_atribuicao_falha() -> None:
    """A regra de ordem mínima vale também na criação e na atribuição direta."""
    with pytest.raises(ValueError, match="maior ou igual a 1"):
        _quadro(ordem=0)
    quadro = _quadro()
    with pytest.raises(ValueError, match="maior ou igual a 1"):
        quadro.ordem = -7
    assert quadro.ordem == 1


def test_id_com_tipo_invalido_falha() -> None:
    """O identificador do quadro não aceita booleanos."""
    with pytest.raises(TypeError, match="número inteiro"):
        _quadro(quadro_id=True)  # type: ignore[arg-type]


def test_remover_tarefa_com_associacao_inconsistente_falha() -> None:
    """A remoção não deve alterar uma associação inconsistente."""
    quadro, tarefa = _quadro(), _tarefa()

    quadro.adicionar_tarefa(tarefa)
    tarefa._quadro = None

    with pytest.raises(ValueError, match="associação válida"):
        quadro.remover_tarefa(tarefa)

    assert quadro._tarefas == [tarefa]


def test_id_pode_ser_definido_uma_vez() -> None:
    """Um quadro sem ID pode receber um identificador persistido."""
    quadro = _quadro(quadro_id=None)

    quadro.id = 10

    assert quadro.id == 10


def test_id_de_quadro_persistido_e_imutavel() -> None:
    """Um quadro persistido não pode ter seu identificador alterado."""
    quadro = _quadro(1)

    with pytest.raises(ValueError, match="imutável"):
        quadro.id = 2

    assert quadro.id == 1


def test_id_de_quadro_persistido_nao_pode_voltar_a_none() -> None:
    """Um identificador persistido não pode ser removido."""
    quadro = _quadro(1)

    with pytest.raises(ValueError, match="imutável"):
        quadro.id = None

    assert quadro.id == 1


@pytest.mark.parametrize("ordem", [True, 1.5, "2"])
def test_ordem_com_tipo_invalido_falha(ordem: object) -> None:
    """A ordem aceita exclusivamente valores inteiros, exceto booleanos."""
    with pytest.raises(TypeError, match="número inteiro"):
        _quadro(ordem=ordem)  # type: ignore[arg-type]


@pytest.mark.parametrize("identificador", [0, -1])
def test_agenda_id_invalido_falha(identificador: int) -> None:
    """O identificador da agenda deve ser positivo."""
    with pytest.raises(ValueError, match="maior ou igual a 1"):
        Quadro(
            agenda_id=identificador,
            ordem=1,
            titulo="Quadro",
            cor="#FFFFFF",
        )
