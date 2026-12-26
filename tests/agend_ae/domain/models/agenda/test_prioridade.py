import pytest

from agend_ae.domain.models.agenda.prioridade import Prioridade


def test_valores_previstos() -> None:
    """A enumeração define exatamente os quatro níveis previstos, em ordem crescente."""
    assert [p.value for p in Prioridade] == ["BAIXA", "MEDIA", "ALTA", "CRITICA"]


def test_obtem_pelo_valor() -> None:
    """É possível obter o membro a partir do texto armazenado."""
    assert Prioridade("CRITICA") is Prioridade.CRITICA


def test_valor_invalido_falha() -> None:
    """Um texto fora dos valores previstos é recusado."""
    with pytest.raises(ValueError, match="URGENTE"):
        Prioridade("URGENTE")


def test_membros_sao_distintos() -> None:
    """Cada nível é um membro diferente e comparável por identidade."""
    assert len(set(Prioridade)) == 4
