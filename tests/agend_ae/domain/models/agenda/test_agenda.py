"""Testes unitários dos models do domínio de Agenda."""

from datetime import UTC, datetime, timedelta
from typing import Any

import pytest

from agend_ae.domain.models.agenda import (
    Agenda,
    AgendaArquivadaError,
    AgendaError,
    Banner,
    ObservadorAgenda,
    Prioridade,
    Quadro,
    StatusAgenda,
    Tarefa,
    TransicaoStatusInvalidaError,
    UltimoQuadroError,
)

# ---------- Subclasses Concretas ----------


# As superclasses são abstratas, então os testes usam subclasses concretas mínimas


class BannerConcreto(Banner):
    """Subclasse concreta usada apenas nos testes de Banner"""


# ---------- Fábricas ----------


def dados_banner() -> dict[str, Any]:
    """Campos válidos de um banner completo."""
    return {
        "titulo": "Faculdade",
        "descricao": "facul",
        "cor": "#1F5FA8",
        "imagem_capa": "faculdade.jpeg",
    }


def criar_banner(**extras: Any) -> BannerConcreto:
    """Cria um BannerConcreto válido, permitindo sobrescrever campos."""
    return BannerConcreto(**(dados_banner() | extras))


def criar_agenda(**extras: Any) -> Agenda:
    """Cria uma Agenda válida, permitindo sobrescrever campos."""
    limite = {"limite_acumulo_alerta": 5}
    return Agenda(**(dados_banner() | limite | extras))


def criar_quadro(**extras: Any) -> Quadro:
    """Cria um Quadro válido, permitindo sobrescrever campos."""
    dados_quadro = {"id": 1, "agenda_id": 1, "ordem": 1}
    return Quadro(**(dados_banner() | dados_quadro | extras))


def criar_tarefa(**extras: Any) -> Tarefa:
    """Cria uma Tarefa válida, permitindo sobrescrever campos."""
    dados_tarefa = {
        "id": 1,
        "quadro_id": 1,
        "ordem": 1,
        "prioridade": Prioridade.CRITICA,
        "data_limite": datetime.now(UTC) + timedelta(days=1),
    }
    return Tarefa(**(dados_banner() | dados_tarefa | extras))


# ---------- StatusAgenda ----------


def test_membros_validos() -> None:
    membros = {status.value for status in StatusAgenda}
    assert membros == {"ATIVA", "ARQUIVADA"}


def test_busca_pelo_valor() -> None:
    assert StatusAgenda("ARQUIVADA") is StatusAgenda.ARQUIVADA


def test_membro_inexistente_levanta_erro() -> None:
    with pytest.raises(ValueError):
        StatusAgenda("Ativa")  # a busca diferencia maiúsculas de minúsculas


# ---------- Exceções ----------


@pytest.mark.parametrize(
    "excecao", [AgendaArquivadaError, TransicaoStatusInvalidaError, UltimoQuadroError]
)
def test_excecoes_herdam_de_agenda_error(excecao: type[Exception]) -> None:
    assert issubclass(excecao, AgendaError)


# ---------- Banner ----------


def test_instancia_banner() -> None:
    with pytest.raises(TypeError, match="abstrata"):
        Banner(**dados_banner())


def test_cria_sem_descricao() -> None:
    dados = dados_banner()
    del dados["descricao"]

    banner = BannerConcreto(**dados)

    assert banner.descricao is None


def test_descricao_so_com_espacos() -> None:
    banner = criar_banner(descricao="        ")

    assert banner.descricao is None


def test_capa_so_com_espacos() -> None:
    banner = criar_banner(imagem_capa="        ")

    assert banner.imagem_capa is None


def test_cria_com_titulo_invalido() -> None:
    with pytest.raises(ValueError, match="em branco"):
        criar_banner(titulo="         ")


def test_cria_com_cor_invalida() -> None:
    with pytest.raises(ValueError, match="hexadecimal"):
        criar_banner(cor="1F5FA8")  # falta o # inicial


def test_verifica_maximo_titulo_valido() -> None:
    titulo = "a" * BannerConcreto.TITULO_MAX

    banner = criar_banner(titulo=titulo)

    assert banner.titulo == titulo


def test_verifica_maximo_titulo_invalido() -> None:
    with pytest.raises(ValueError, match="no máximo"):
        criar_banner(titulo="a" * (BannerConcreto.TITULO_MAX + 1))


def test_verifica_maximo_descricao_valida() -> None:
    descricao = "a" * BannerConcreto.DESCRICAO_MAX

    banner = criar_banner(descricao=descricao)

    assert banner.descricao == descricao


def test_verifica_maximo_descricao_invalida() -> None:
    with pytest.raises(ValueError, match="no máximo"):
        criar_banner(descricao="a" * (BannerConcreto.DESCRICAO_MAX + 1))


def test_atualiza_de_forma_valida() -> None:
    banner = criar_banner()

    banner.atualizar_banner(
        titulo="Trabalho",
        descricao="trabalho",
        cor="#000000",
        imagem_capa="trabalho.jpeg",
    )

    assert banner.titulo == "Trabalho"
    assert banner.descricao == "trabalho"
    assert banner.cor == "#000000"
    assert banner.imagem_capa == "trabalho.jpeg"


def test_atualiza_com_titulo_invalido() -> None:
    banner = criar_banner()

    with pytest.raises(ValueError, match="em branco"):
        banner.atualizar_banner(
            titulo="        ",
            descricao="trabalho",
            cor="#000000",
            imagem_capa="trabalho.jpeg",
        )

    # A validação acontece antes de qualquer alteração, então nada muda
    assert banner.titulo == "Faculdade"
    assert banner.descricao == "facul"
    assert banner.cor == "#1F5FA8"
    assert banner.imagem_capa == "faculdade.jpeg"


def test_atualiza_com_cor_invalida() -> None:
    banner = criar_banner()

    with pytest.raises(ValueError, match="hexadecimal"):
        banner.atualizar_banner(
            titulo="Faculdade",
            descricao="trabalho",
            cor="cor #1F5FA8",  # texto antes do padrão
            imagem_capa="trabalho.jpeg",
        )

    assert banner.titulo == "Faculdade"
    assert banner.descricao == "facul"
    assert banner.cor == "#1F5FA8"
    assert banner.imagem_capa == "faculdade.jpeg"


# ---------- ObservadorAgenda ----------


def test_instancia_observador_agenda() -> None:
    with pytest.raises(TypeError, match="notificar_acumulo"):
        ObservadorAgenda()  # type: ignore[abstract]


def test_instancia_observador_sem_implementar_metodo_abstrato() -> None:
    class ObservadorIncompleto(ObservadorAgenda):
        """Subclasse que não implementa notificar_acumulo()"""

    with pytest.raises(TypeError, match="notificar_acumulo"):
        ObservadorIncompleto()  # type: ignore[abstract]


# ---------- Agenda ----------


def test_agenda_nova_nasce_com_valores_padrao() -> None:
    agenda_teste = criar_agenda()

    assert agenda_teste.id is None
    assert agenda_teste.status is StatusAgenda.ATIVA
    assert agenda_teste.data_atualizacao is None


def test_valida_primeira_definicao_do_id() -> None:
    agenda_teste = criar_agenda()

    agenda_teste.id = 1

    assert agenda_teste.id == 1
    assert agenda_teste.data_atualizacao is None


@pytest.mark.parametrize("campo", ["id", "limite_acumulo_alerta"])
@pytest.mark.parametrize(
    ("valor", "erro"), [(True, TypeError), ("três", TypeError), (0, ValueError)]
)
def test_invalida_id_limite_invalidos(
    campo: str, valor: Any, erro: type[Exception]
) -> None:
    with pytest.raises(erro, match=f"O {campo} deve ser"):
        criar_agenda(**{campo: valor})


def test_invalida_status_invalido() -> None:
    with pytest.raises(TypeError, match="O status deve ser"):
        criar_agenda(status="StatusAgenda.ATIVA")


def test_invalida_alteracao_do_id() -> None:
    agenda_teste = criar_agenda(id=1)

    with pytest.raises(ValueError, match="não pode ser alterado"):
        agenda_teste.id = 2

    assert agenda_teste.id == 1


def test_mudar_limite_registra_alteracao() -> None:
    agenda_teste = criar_agenda()

    assert agenda_teste.data_atualizacao is None

    antes = datetime.now(UTC)

    agenda_teste.limite_acumulo_alerta = 10

    depois = datetime.now(UTC)

    assert agenda_teste.limite_acumulo_alerta == 10
    assert agenda_teste.data_atualizacao is not None
    assert antes <= agenda_teste.data_atualizacao <= depois


def test_limite_invalido_nao_registra_alteracao() -> None:
    agenda_teste = criar_agenda()

    assert agenda_teste.data_atualizacao is None

    with pytest.raises(ValueError, match="maior que zero"):
        agenda_teste.limite_acumulo_alerta = 0

    assert agenda_teste.limite_acumulo_alerta == 5
    assert agenda_teste.data_atualizacao is None


def test_atualizar_banner_registra_alteracao() -> None:
    agenda_teste = criar_agenda()

    assert agenda_teste.data_atualizacao is None

    antes = datetime.now(UTC)

    agenda_teste.atualizar_banner(
        titulo="Trabalho", descricao="trab", cor="#FFFFFF", imagem_capa="trabalho.jpeg"
    )

    depois = datetime.now(UTC)

    assert agenda_teste.titulo == "Trabalho"
    assert agenda_teste.descricao == "trab"
    assert agenda_teste.cor == "#FFFFFF"
    assert agenda_teste.imagem_capa == "trabalho.jpeg"

    assert agenda_teste.data_atualizacao is not None
    assert antes <= agenda_teste.data_atualizacao <= depois


def test_atualizar_banner_invalido_nao_registra_alteracao() -> None:
    agenda_teste = criar_agenda()

    assert agenda_teste.data_atualizacao is None

    with pytest.raises(ValueError, match="em branco"):
        agenda_teste.atualizar_banner(
            titulo="    ", descricao="trab", cor="#FFFFFF", imagem_capa="trabalho.jpeg"
        )

    assert agenda_teste.data_atualizacao is None


def test_valida_arquivamento() -> None:
    agenda_teste = criar_agenda()

    assert agenda_teste.data_atualizacao is None

    agenda_teste.arquivar()

    assert agenda_teste.status is StatusAgenda.ARQUIVADA

    assert agenda_teste.data_atualizacao is not None


def test_valida_reativacao() -> None:
    agenda_teste = criar_agenda(status=StatusAgenda.ARQUIVADA)

    assert agenda_teste.data_atualizacao is None

    agenda_teste.reativar()

    assert agenda_teste.status is StatusAgenda.ATIVA

    assert agenda_teste.data_atualizacao is not None


def test_invalida_arquivamento_repetido() -> None:
    agenda_teste = criar_agenda(status=StatusAgenda.ARQUIVADA)

    assert agenda_teste.data_atualizacao is None

    with pytest.raises(TransicaoStatusInvalidaError, match="já está arquivada"):
        agenda_teste.arquivar()

    assert agenda_teste.data_atualizacao is None


def test_invalida_reativacao_repetida() -> None:
    agenda_teste = criar_agenda()

    assert agenda_teste.data_atualizacao is None

    with pytest.raises(TransicaoStatusInvalidaError, match="já está ativa"):
        agenda_teste.reativar()

    assert agenda_teste.data_atualizacao is None


def test_valida_adicao_do_quadro() -> None:
    agenda_teste = criar_agenda(id=1)
    quadro_teste = criar_quadro()

    assert agenda_teste.data_atualizacao is None
    assert agenda_teste.listar_quadros() == []

    agenda_teste.adicionar_quadro(quadro_teste)

    assert agenda_teste.data_atualizacao is not None
    assert agenda_teste.listar_quadros() == [quadro_teste]


def test_valida_ordem_da_lista_de_quadros() -> None:
    agenda_teste = criar_agenda(id=1)
    quadro_teste_1 = criar_quadro()
    quadro_teste_2 = criar_quadro(id=2, ordem=2)

    agenda_teste.adicionar_quadro(quadro_teste_2)
    agenda_teste.adicionar_quadro(quadro_teste_1)

    ordem = [quadro.ordem for quadro in agenda_teste.listar_quadros()]
    assert ordem == [1, 2]


def test_valida_integridade_da_lista_de_quadros() -> None:
    agenda_teste = criar_agenda(id=1)
    quadro_teste = criar_quadro()
    agenda_teste.adicionar_quadro(quadro_teste)

    assert agenda_teste.listar_quadros() == [quadro_teste]

    agenda_teste.listar_quadros().clear()

    assert agenda_teste.listar_quadros() == [quadro_teste]


@pytest.mark.parametrize(
    ("dados_agenda", "dados_quadro", "erro", "mensagem"),
    [
        (
            {"id": 1, "status": StatusAgenda.ARQUIVADA},
            {},
            AgendaArquivadaError,
            "arquivada não recebe quadros",
        ),
        ({}, {}, ValueError, "precisa ter id para receber quadros"),
        ({"id": 1}, {"agenda_id": 2}, ValueError, "pertence a outra agenda"),
    ],
)
def test_valida_regras_de_adicao_do_quadro(
    dados_agenda: dict[str, Any],
    dados_quadro: dict[str, Any],
    erro: type[Exception],
    mensagem: str,
) -> None:

    agenda_teste = criar_agenda(**dados_agenda)
    quadro_teste = criar_quadro(**dados_quadro)

    with pytest.raises(erro, match=mensagem):
        agenda_teste.adicionar_quadro(quadro_teste)

    assert agenda_teste.listar_quadros() == []
    assert agenda_teste.data_atualizacao is None


def test_valida_regra_de_tipo_do_quadro() -> None:

    agenda_teste = criar_agenda()
    with pytest.raises(TypeError, match="deve ser um Quadro"):
        agenda_teste.adicionar_quadro("quadro")  # type: ignore[arg-type]

    assert agenda_teste.listar_quadros() == []
    assert agenda_teste.data_atualizacao is None


def test_invalida_adicao_de_quadro_repetido() -> None:

    agenda_teste = criar_agenda(id=1)
    quadro_teste = criar_quadro()

    agenda_teste.adicionar_quadro(quadro_teste)

    with pytest.raises(ValueError, match="já está na agenda"):
        agenda_teste.adicionar_quadro(quadro_teste)

    assert agenda_teste.listar_quadros() == [quadro_teste]


def test_valida_remocao_do_quadro() -> None:

    agenda_teste = criar_agenda(id=1)
    quadro_teste_1 = criar_quadro()
    quadro_teste_2 = criar_quadro(id=2, ordem=2)

    agenda_teste.adicionar_quadro(quadro_teste_1)
    agenda_teste.adicionar_quadro(quadro_teste_2)

    assert quadro_teste_1.id is not None

    agenda_teste.data_atualizacao = None
    agenda_teste.remover_quadro(quadro_teste_1.id)

    assert agenda_teste.listar_quadros() == [quadro_teste_2]
    assert agenda_teste.data_atualizacao is not None


def test_invalida_remocao_do_ultimo_quadro() -> None:
    agenda_teste = criar_agenda(id=1)
    quadro_teste_1 = criar_quadro()

    agenda_teste.adicionar_quadro(quadro_teste_1)

    assert quadro_teste_1.id is not None

    with pytest.raises(UltimoQuadroError, match="precisa ter ao menos um quadro"):
        agenda_teste.remover_quadro(quadro_teste_1.id)

    assert agenda_teste.listar_quadros() == [quadro_teste_1]


def test_invalida_remocao_de_quadro_inexistente() -> None:
    agenda_teste = criar_agenda(id=1)
    quadro_teste_1 = criar_quadro()

    agenda_teste.adicionar_quadro(quadro_teste_1)
    assert agenda_teste.listar_quadros() == [quadro_teste_1]

    with pytest.raises(ValueError, match="agenda não tem o quadro"):
        agenda_teste.remover_quadro(99)

    assert agenda_teste.listar_quadros() == [quadro_teste_1]


def test_invalida_remocao_de_agenda_arquivada() -> None:

    agenda_teste = criar_agenda(id=1)
    quadro_teste_1 = criar_quadro()
    quadro_teste_2 = criar_quadro(id=2, ordem=2)

    agenda_teste.adicionar_quadro(quadro_teste_1)
    agenda_teste.adicionar_quadro(quadro_teste_2)

    agenda_teste.arquivar()

    assert quadro_teste_1.id is not None
    assert quadro_teste_2.id is not None

    with pytest.raises(AgendaArquivadaError, match="arquivada não perde quadros"):
        agenda_teste.remover_quadro(quadro_teste_1.id)

    assert agenda_teste.listar_quadros() == [quadro_teste_1, quadro_teste_2]


def test_valida_regra_de_ordem_dos_quadros() -> None:
    agenda_teste = criar_agenda(id=1)
    quadro_teste_1 = criar_quadro()
    quadro_teste_2 = criar_quadro(id=2, ordem=1)

    agenda_teste.adicionar_quadro(quadro_teste_1)

    with pytest.raises(ValueError, match="já tem um quadro na posição"):
        agenda_teste.adicionar_quadro(quadro_teste_2)

    assert agenda_teste.listar_quadros() == [quadro_teste_1]


def test_valida_carregamento_de_agenda_arquivada() -> None:
    quadro_teste_1 = criar_quadro()
    quadro_teste_2 = criar_quadro(id=2, ordem=2)
    agenda_teste = criar_agenda(
        id=1, status=StatusAgenda.ARQUIVADA, quadros=[quadro_teste_1, quadro_teste_2]
    )

    assert agenda_teste.listar_quadros() == [quadro_teste_1, quadro_teste_2]
    assert agenda_teste.data_atualizacao is None


def test_invalida_carregamento_de_agenda_com_quadros_estrangeiros() -> None:

    with pytest.raises(ValueError, match="pertence a outra agenda"):
        criar_agenda(id=1, quadros=[criar_quadro(agenda_id=2)])


@pytest.mark.parametrize(
    ("status_tarefas", "progresso"),
    [
        ([], 0),
        ([False, False], 0),
        ([True, False], 50),
        ([True, True], 100),
    ],
)
def test_valida_calculo_do_progresso(
    status_tarefas: list[bool],
    progresso: float,
) -> None:

    quadro_teste = criar_quadro()

    for numero, concluida in enumerate(status_tarefas, start=1):
        quadro_teste.adicionar_tarefa(
            criar_tarefa(id=numero, ordem=numero, concluida=concluida)
        )

    agenda_teste = criar_agenda(id=1, quadros=[quadro_teste])

    assert agenda_teste.calcular_progresso() == progresso


def test_valida_progresso_de_quadros_com_diferentes_tamanhos() -> None:

    quadro_teste_1 = criar_quadro()
    quadro_teste_1.adicionar_tarefa(criar_tarefa(concluida=True))

    quadro_teste_2 = criar_quadro(id=2, ordem=2)

    for numero in range(1, 4):
        quadro_teste_2.adicionar_tarefa(
            criar_tarefa(id=numero, quadro_id=2, ordem=numero)
        )

    agenda_teste = criar_agenda(id=1, quadros=[quadro_teste_1, quadro_teste_2])

    assert agenda_teste.calcular_progresso() == 25


def test_valida_progresso_de_agenda_arquivada() -> None:

    quadro_teste = criar_quadro()
    quadro_teste.adicionar_tarefa(criar_tarefa(concluida=True))

    agenda_teste = criar_agenda(
        id=1, quadros=[quadro_teste], status=StatusAgenda.ARQUIVADA
    )

    assert agenda_teste.calcular_progresso() == 100
    assert agenda_teste.data_atualizacao is None

