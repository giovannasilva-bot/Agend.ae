"""Testes unitários dos models do domínio de Agenda."""

from typing import Any

import pytest

from agend_ae.domain.models.agenda import (
    AgendaArquivadaError,
    AgendaError,
    Banner,
    StatusAgenda,
    TransicaoStatusInvalidaError,
    UltimoQuadroError,
)


# Banner é abstrata, então os testes usam uma subclasse concreta mínima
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


# ---------- StatusAgenda ----------


def test_membros_validos() -> None:
    # A modelagem prevê apenas os estados ATIVA e ARQUIVADA
    membros = {status.value for status in StatusAgenda}
    assert membros == {"ATIVA", "ARQUIVADA"}


def test_busca_pelo_valor() -> None:
    # Cada membro de um Enum é único, então a busca pelo nova_cor devolve o mesmo objeto
    assert StatusAgenda("ARQUIVADA") is StatusAgenda.ARQUIVADA


def test_membro_inexistente_levanta_erro() -> None:
    # A busca diferencia maiúsculas de minúsculas: "Ativa" não é um nova_cor válido
    with pytest.raises(ValueError):
        StatusAgenda("Ativa")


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
    # Descrição só com espaços é tratada como ausência de descrição
    banner = criar_banner(descricao="        ")

    assert banner.descricao is None


def test_capa_so_com_espacos() -> None:
    # Capa só com espaços é tratada como ausência de capa
    banner = criar_banner(imagem_capa="        ")

    assert banner.imagem_capa is None


def test_cria_com_titulo_invalido() -> None:
    with pytest.raises(ValueError, match="em branco"):
        criar_banner(titulo="         ")


def test_cria_com_cor_invalida() -> None:
    # Sem o # inicial, a cor não segue o formato #RRGGBB
    with pytest.raises(ValueError, match="hexadecimal"):
        criar_banner(cor="1F5FA8")


def test_verifica_maximo_titulo_valido() -> None:
    # Exatamente no limite o título ainda é válido
    titulo = "a" * BannerConcreto.TITULO_MAX

    banner = criar_banner(titulo=titulo)

    assert banner.titulo == titulo


def test_verifica_maximo_titulo_invalido() -> None:
    # Um caractere acima do limite já torna o título inválido
    with pytest.raises(ValueError, match="no máximo"):
        criar_banner(titulo="a" * (BannerConcreto.TITULO_MAX + 1))


def test_verifica_maximo_descricao_valida() -> None:
    # Exatamente no limite a descrição ainda é válida
    descricao = "a" * BannerConcreto.DESCRICAO_MAX

    banner = criar_banner(descricao=descricao)

    assert banner.descricao == descricao


def test_verifica_maximo_descricao_invalida() -> None:
    # Um caractere acima do limite já torna a descrição inválida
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

    # Texto antes do padrão também é recusado, pois a cor inteira precisa ser #RRGGBB
    with pytest.raises(ValueError, match="hexadecimal"):
        banner.atualizar_banner(
            titulo="Faculdade",
            descricao="trabalho",
            cor="cor #1F5FA8",
            imagem_capa="trabalho.jpeg",
        )

    assert banner.titulo == "Faculdade"
    assert banner.descricao == "facul"
    assert banner.cor == "#1F5FA8"
    assert banner.imagem_capa == "faculdade.jpeg"
