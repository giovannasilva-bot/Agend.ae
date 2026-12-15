"""Testes unitários dos models do domínio de usuário."""

from dataclasses import fields
from datetime import date, datetime
from typing import Any

import pytest

from agend_ae.domain.models.usuario import (
    Admin,
    Cliente,
    NivelAcesso,
    Permissao,
    Usuario,
)
from agend_ae.domain.models.usuario import cliente as cliente_module


# Substituir classes auxiliares após a integração
class HAdmin:
    """Classe auxiliar que será removida futuramente"""

class HCliente:
    """Classe auxiliar que será removida futuramente"""

class Agenda:
    """Classe auxiliar que será removida futuramente"""


# Data fixa para os testes de idade não dependerem do dia da execução
HOJE = date(2026, 6, 15)


class DataFixa(date):
    """Substitui date para controlar o retorno de today()."""

    atual = HOJE

    @classmethod
    def today(cls) -> "DataFixa":
        """Retorna a data definida em `atual`."""
        return cls(cls.atual.year, cls.atual.month, cls.atual.day)


@pytest.fixture(autouse=True)
def data_fixa(monkeypatch: pytest.MonkeyPatch) -> None:
    """Congela a data usada pelo módulo de Cliente."""
    monkeypatch.setattr(DataFixa, "atual", HOJE)
    monkeypatch.setattr(cliente_module, "date", DataFixa)


# ---------- Fábricas ----------


def dados_usuario() -> dict[str, Any]:
    """Campos obrigatórios comuns a todo usuário."""
    return {"email": "ana@email.com", "nome": "Ana", "senha_hash": "hash-secreto"}


def dados_timestamp() -> dict[str, Any]:
    """Campos exigidos pelo TimestampMixin provisório."""
    return {"data_criacao": datetime(2026, 1, 1), "data_atualizacao": None}


def criar_cliente(**extras: Any) -> Cliente:
    """Cria um Cliente válido, permitindo sobrescrever campos."""
    dados: dict[str, Any] = {
        **dados_usuario(),
        **dados_timestamp(),
        "data_nascimento": date(2000, 1, 1),
        "historico": HCliente(),
    }
    return Cliente(**(dados | extras))


def criar_admin(**extras: Any) -> Admin:
    """Cria um Admin válido, permitindo sobrescrever campos."""
    dados: dict[str, Any] = {
        **dados_usuario(),
        **dados_timestamp(),
        "nivel_acesso": NivelAcesso(id=1, nome="LEITOR"),
        "historico": HAdmin(),
    }
    return Admin(**(dados | extras))


# ---------- Usuario ----------


def test_usuario_nao_pode_ser_instanciado() -> None:
    with pytest.raises(TypeError, match="abstrata"):
        Usuario(**dados_usuario())


@pytest.mark.parametrize("classe", [Cliente, Admin])
def test_concretas_herdam_de_usuario(classe: type) -> None:
    assert issubclass(classe, Usuario)


@pytest.mark.parametrize("fabrica", [criar_cliente, criar_admin])
def test_valores_padrao_de_usuario(fabrica: Any) -> None:
    usuario = fabrica()

    assert usuario.id is None
    assert usuario.imagem_perfil is None
    assert usuario.ativo is True


@pytest.mark.parametrize("fabrica", [criar_cliente, criar_admin])
def test_senha_hash_nao_aparece_no_repr(fabrica: Any) -> None:
    usuario = fabrica()

    assert usuario.senha_hash == "hash-secreto"
    assert "hash-secreto" not in repr(usuario)
    assert "senha_hash" not in repr(usuario)


@pytest.mark.parametrize("campo", ["email", "nome", "senha_hash"])
def test_campos_obrigatorios_de_usuario(campo: str) -> None:
    dados = {
        **dados_usuario(),
        **dados_timestamp(),
        "data_nascimento": date(2000, 1, 1),
        "historico": HCliente(),
    }
    del dados[campo]

    with pytest.raises(TypeError, match=campo):
        Cliente(**dados)


# ---------- Cliente ----------


@pytest.mark.parametrize(
    ("nascimento", "idade_esperada"),
    [
        (date(2000, 6, 14), 26),  # aniversário foi ontem
        (date(2000, 6, 15), 26),  # aniversário é hoje
        (date(2000, 6, 16), 25),  # aniversário é amanhã
    ],
)
def test_idade_considera_o_aniversario(
    nascimento: date, idade_esperada: int
) -> None:
    cliente = criar_cliente(data_nascimento=nascimento)

    assert cliente.get_idade() == idade_esperada
    assert cliente.idade == idade_esperada


@pytest.mark.parametrize(
    ("hoje", "idade_esperada"),
    [(date(2026, 2, 28), 21), (date(2026, 3, 1), 22)],
)
def test_idade_de_nascido_em_29_de_fevereiro(
    monkeypatch: pytest.MonkeyPatch, hoje: date, idade_esperada: int
) -> None:
    monkeypatch.setattr(DataFixa, "atual", hoje)

    cliente = criar_cliente(data_nascimento=date(2004, 2, 29))

    assert cliente.idade == idade_esperada


def test_idade_acompanha_a_data_de_nascimento() -> None:
    cliente = criar_cliente(data_nascimento=date(2000, 1, 1))

    cliente.data_nascimento = date(2010, 1, 1)

    assert cliente.idade == 16


def test_idade_e_derivada_e_somente_leitura() -> None:
    cliente = criar_cliente()

    assert "idade" not in {campo.name for campo in fields(cliente)}
    with pytest.raises(AttributeError):
        setattr(cliente, "idade", 99)  # noqa: B010


# ---------- Admin ----------


def test_admin_novo_nao_tem_ultimo_acesso() -> None:
    assert criar_admin().ultimo_acesso is None


def test_admin_criacao() -> None:
    nivel = NivelAcesso(id=2, nome="ANALISTA")
    historico = HAdmin()

    admin = criar_admin(nivel_acesso=nivel, historico=historico)

    assert admin.nivel_acesso is nivel
    assert admin.historico is historico


# ---------- NivelAcesso e Permissao ----------


def test_permissao_criacao() -> None:
    permissao = Permissao(id=1, chave="metricas.ler", descricao="Consultar métricas")

    assert permissao.id == 1
    assert permissao.chave == "metricas.ler"
    assert permissao.descricao == "Consultar métricas"


def test_nivel_de_acesso_criacao() -> None:
    assert NivelAcesso(id=None, nome="SUPORTE")


def test_nivel_de_acesso_associa_permissoes() -> None:
    permissao = Permissao(id=1, chave="metricas.ler", descricao="Consultar métricas")

    nivel = NivelAcesso(id=1, nome="LEITOR", permissoes=[permissao])

    assert nivel.permissoes == [permissao]
