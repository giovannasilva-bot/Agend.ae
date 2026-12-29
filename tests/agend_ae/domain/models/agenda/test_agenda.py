"""Testes unitários dos models do domínio de Agenda."""

from datetime import UTC, datetime
from typing import Any

import pytest

from agend_ae.domain.models.agenda import (
    Agenda,
    AgendaArquivadaError,
    AgendaError,
    Banner,
    ObservadorAgenda,
    StatusAgenda,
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
