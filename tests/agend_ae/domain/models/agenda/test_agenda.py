"""Testes unitários dos models do domínio de Agenda."""

import pytest

from agend_ae.domain.models.agenda import (
    AgendaArquivadaError,
    AgendaError,
    StatusAgenda,
    TransicaoStatusInvalidaError,
    UltimoQuadroError,
)

# ---------- StatusAgenda ----------


def test_membros_validos() -> None:
    # A modelagem prevê apenas os estados ATIVA e ARQUIVADA
    membros = {status.value for status in StatusAgenda}
    assert membros == {"ATIVA", "ARQUIVADA"}


def test_busca_pelo_valor() -> None:
    # Cada membro de um Enum é único, então a busca pelo valor devolve o mesmo objeto
    assert StatusAgenda("ARQUIVADA") is StatusAgenda.ARQUIVADA


def test_membro_inexistente_levanta_erro() -> None:
    # A busca diferencia maiúsculas de minúsculas: "Ativa" não é um valor válido
    with pytest.raises(ValueError):
        StatusAgenda("Ativa")


# ---------- Exceções ----------


@pytest.mark.parametrize(
    "excecao", [AgendaArquivadaError, TransicaoStatusInvalidaError, UltimoQuadroError]
)
def test_excecoes_herdam_de_agenda_error(excecao: type[Exception]) -> None:
    assert issubclass(excecao, AgendaError)
