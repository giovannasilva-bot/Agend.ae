"""Testes unitários do TimestampMixin."""

from datetime import UTC, date, datetime, timedelta
from typing import Any, Final

import pytest

from agend_ae.domain.mixins import TimestampMixin

# Data fixa para os testes não dependerem do momento da execução
DATA_FIXA: Final = datetime(2026, 12, 1, 4, 0, tzinfo=UTC)


# ---------- TimestampMixin ----------


def test_gera_data_criacao_quando_nao_informada() -> None:
    # O horário exato não é previsível, então a data é cercada por dois instantes
    antes = datetime.now(UTC)
    timestamp_teste = TimestampMixin()
    depois = datetime.now(UTC)

    assert antes <= timestamp_teste.data_criacao <= depois


def test_data_atualizacao_comeca_vazia() -> None:
    timestamp_teste = TimestampMixin()

    assert timestamp_teste.data_atualizacao is None


def test_datas_informadas_sao_mantidas() -> None:
    um_dia_depois = DATA_FIXA + timedelta(days=1)

    timestamp_teste = TimestampMixin(
        data_criacao=DATA_FIXA, data_atualizacao=um_dia_depois
    )

    assert timestamp_teste.data_criacao == DATA_FIXA
    assert timestamp_teste.data_atualizacao == um_dia_depois


@pytest.mark.parametrize("campo", ["data_criacao", "data_atualizacao"])
def test_data_sem_fuso_levanta_erro(campo: str) -> None:
    data_sem_fuso = datetime(2026, 12, 1, 4, 0)

    with pytest.raises(ValueError, match=f"{campo} precisa ter fuso"):
        TimestampMixin(**{campo: data_sem_fuso})


@pytest.mark.parametrize(
    "valor",
    [
        None,
        date(2026, 12, 1),  # date não tem horário nem fuso
        "2026-12-01",
    ],
)
def test_data_criacao_com_tipo_invalido_levanta_erro(valor: Any) -> None:
    with pytest.raises(TypeError, match="data_criacao deve ser um datetime"):
        TimestampMixin(data_criacao=valor)


def test_atualizacao_anterior_a_criacao_levanta_erro() -> None:
    um_dia_antes = DATA_FIXA - timedelta(days=1)

    with pytest.raises(ValueError, match="anterior"):
        TimestampMixin(data_criacao=DATA_FIXA, data_atualizacao=um_dia_antes)


def test_registra_o_momento_da_atualizacao() -> None:
    timestamp_teste = TimestampMixin(data_criacao=DATA_FIXA)

    antes = datetime.now(UTC)
    timestamp_teste._registrar_atualizacao()
    depois = datetime.now(UTC)

    assert timestamp_teste.data_atualizacao is not None
    assert antes <= timestamp_teste.data_atualizacao <= depois


def test_objetos_com_as_mesmas_datas_sao_diferentes() -> None:
    assert TimestampMixin(data_criacao=DATA_FIXA) != TimestampMixin(
        data_criacao=DATA_FIXA
    )
